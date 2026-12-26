"""Contract between the evaluator and a system under test."""

from dataclasses import dataclass, field
from typing import Any, Protocol


@dataclass
class Reply:
    text: str
    """Raw output. The evaluator parses it, so adapters must not repair it."""
    metadata: dict[str, Any] = field(default_factory=dict)


class AdapterError(Exception):
    """One request failed. The run continues and records a protocol failure."""

    def __init__(self, kind: str, message: str):
        super().__init__(message)
        self.kind = kind


class SetupError(Exception):
    """The system cannot be used at all, so the run must stop."""


class Adapter(Protocol):
    def metadata(self) -> dict[str, Any]:
        """Settings needed to repeat the run. Must not contain secrets."""

    def respond(self, view: dict[str, Any]) -> Reply:
        """Answer one case, given only ``Case.model_view()``."""
