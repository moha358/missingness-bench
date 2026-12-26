"""Adapter for servers with an OpenAI-compatible chat completions endpoint.

Ollama, LM Studio, llama.cpp and vLLM offer one locally; so do several paid APIs.
"""

import json
import os
import urllib.error
import urllib.request
from typing import Any
from urllib.parse import urlsplit

from ..prompt import PROMPT_VERSION, PROMPTS, render
from ..schemas import ModelResponse
from .base import AdapterError, Reply, SetupError

# Answers that will not change on the next case.
_FATAL = {
    400: "the server rejected the request settings", 401: "authentication failed",
    403: "access denied", 404: "no such URL or model",
}
_NO_CREDIT = "insufficient_quota"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """Following a redirect could hand the API key to another host."""

    def redirect_request(self, *args: Any, **kwargs: Any) -> None:
        return None


class ChatAdapter:
    def __init__(
        self,
        base_url: str,
        model: str,
        *,
        temperature: float | None = None,
        reasoning_effort: str | None = None,
        seed: int = 0,
        max_tokens: int = 2048,
        timeout: float = 120.0,
        json_schema: bool = False,
        api_key_env: str | None = None,
        prompt_version: str = PROMPT_VERSION,
    ):
        parts = urlsplit(base_url)
        if parts.scheme not in ("http", "https") or not parts.hostname:
            raise SetupError("the base URL must start with http:// or https://")
        if parts.username or parts.password or parts.query:
            raise SetupError("the base URL is recorded, so it must not contain credentials")
        self._key = None
        if api_key_env:
            self._key = os.environ.get(api_key_env)
            if not self._key:
                raise SetupError(f"environment variable {api_key_env} is not set")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.json_schema = json_schema
        self.prompt_version = prompt_version
        self.system_prompt = PROMPTS[prompt_version]
        self.settings: dict[str, Any] = {"model": model, "seed": seed}
        if reasoning_effort:
            if temperature is not None:
                raise SetupError("set either a temperature or a reasoning effort, not both")
            # Reasoning models may reject "temperature" and "max_tokens".
            self.settings["reasoning_effort"] = reasoning_effort
            self.settings["max_completion_tokens"] = max_tokens
        else:
            self.settings["temperature"] = 0.0 if temperature is None else temperature
            self.settings["max_tokens"] = max_tokens
        self._opener = urllib.request.build_opener(_NoRedirect)

    def metadata(self) -> dict[str, Any]:
        return {
            "adapter": "chat", "base_url": self.base_url, **self.settings,
            "timeout": self.timeout, "json_schema": self.json_schema,
            "prompt_version": self.prompt_version, "system_prompt": self.system_prompt,
            "confidence_source": "self_reported",
        }

    def respond(self, view: dict[str, Any]) -> Reply:
        body: dict[str, Any] = {
            **self.settings,
            "messages": [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": render(view)},
            ],
        }
        if self.json_schema:
            body["response_format"] = {
                "type": "json_schema",
                "json_schema": {
                    "name": "model_response", "schema": ModelResponse.model_json_schema(),
                },
            }
        headers = {"Content-Type": "application/json"}
        if self._key:
            headers["Authorization"] = f"Bearer {self._key}"
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions", json.dumps(body).encode(), headers
        )
        try:
            with self._opener.open(request, timeout=self.timeout) as response:
                payload = json.load(response)
            choice = payload["choices"][0]
            text = choice["message"]["content"] or ""
        except urllib.error.HTTPError as error:
            code, detail = _error_code(error)
            if error.code in _FATAL:
                raise SetupError(f"HTTP {error.code}: {_FATAL[error.code]}{detail}") from None
            if code == _NO_CREDIT:
                raise SetupError(f"HTTP {error.code}: the account has no credit left") from None
            raise AdapterError("api_error", f"HTTP {error.code}{detail}") from None
        except TimeoutError:
            raise AdapterError("timeout", f"no reply within {self.timeout} s") from None
        except urllib.error.URLError as error:
            if isinstance(error.reason, TimeoutError):
                raise AdapterError("timeout", f"no reply within {self.timeout} s") from None
            raise SetupError(f"cannot reach {self.base_url}: {error.reason}") from None
        except (OSError, ValueError, KeyError, IndexError, TypeError) as error:
            raise AdapterError("api_error", f"unusable reply: {type(error).__name__}") from None
        return Reply(
            text.encode("utf-8", "replace").decode(),  # lone surrogates cannot be saved
            {
                "served_model": payload.get("model"),
                "system_fingerprint": payload.get("system_fingerprint"),
                "finish_reason": choice.get("finish_reason"),
                "usage": payload.get("usage"),
            },
        )


def _error_code(error: urllib.error.HTTPError) -> tuple[str | None, str]:
    """Return the error code and a description. The message can echo part of the key."""
    try:
        body = json.load(error)["error"]
        code, param = body.get("code"), body.get("param")
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None, ""
    parts = [f"{k}={v}" for k, v in (("code", code), ("param", param)) if v]
    return code, f" ({', '.join(parts)})" if parts else ""
