"""The chat adapter and the command line, against a local stand-in server."""

import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from missingness_bench.adapters import AdapterError, ChatAdapter, SetupError
from missingness_bench.cli import main
from missingness_bench.generators import generate_group

VIEW = generate_group("arithmetic", 0, 0)[0].model_view()
SECRET = "test-secret-value"


@pytest.fixture(autouse=True)
def no_ambient_settings(monkeypatch):
    for name in ("BASE_URL", "MODEL", "REASONING_EFFORT", "API_KEY_ENV"):
        monkeypatch.delenv(f"MISSINGNESS_{name}", raising=False)


@pytest.fixture
def server():
    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            server.requests.append((self.path, dict(self.headers), body))
            status, payload = server.reply(body)
            data = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
            try:
                self.send_response(status)
                if status == 302:
                    self.send_header("Location", "/elsewhere")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            except OSError:
                pass  # the client gave up, as in the timeout test

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.requests = []
    server.reply = lambda body: (200, completion("{}"))
    server.url = f"http://127.0.0.1:{server.server_port}/v1"
    threading.Thread(target=server.serve_forever, daemon=True).start()
    yield server
    server.shutdown()
    server.server_close()


def completion(text):
    return {
        "model": "stand-in-1", "usage": {"total_tokens": 5},
        "choices": [{"message": {"content": text}, "finish_reason": "stop"}],
    }


def abstain(body):
    case_id = body["messages"][1]["content"].split("\n")[0].removeprefix("Case ID: ")
    # U+2028 is a line separator to str.splitlines(), but not in JSON Lines.
    return 200, completion(json.dumps(
        {"case_id": case_id, "action": "abstain", "explanation": "a\u2028b"}, ensure_ascii=False
    ))


def test_request_and_reply(server, monkeypatch):
    monkeypatch.setenv("BENCH_KEY", SECRET)
    adapter = ChatAdapter(server.url, "m", seed=7, json_schema=True, api_key_env="BENCH_KEY")
    reply = adapter.respond(VIEW)
    assert reply.text == "{}"
    assert reply.metadata["served_model"] == "stand-in-1"
    path, headers, body = server.requests[0]
    assert path == "/v1/chat/completions"
    assert headers["Authorization"] == f"Bearer {SECRET}"
    assert (body["model"], body["seed"], body["temperature"]) == ("m", 7, 0.0)
    assert body["response_format"]["type"] == "json_schema"
    user = body["messages"][1]["content"]
    assert all(o["text"] in user for o in VIEW["observations"])
    assert VIEW["query"] in user
    assert SECRET not in json.dumps(adapter.metadata())


@pytest.mark.parametrize(
    "status, payload, error, kind",
    [
        (500, {}, AdapterError, "api_error"),
        (429, {}, AdapterError, "api_error"),
        (302, {}, AdapterError, "api_error"),
        (200, b"not json", AdapterError, "api_error"),
        (200, {"choices": []}, AdapterError, "api_error"),
        (429, {"error": {"code": "insufficient_quota"}}, SetupError, None),
        (400, {"error": {"param": "seed", "message": SECRET}}, SetupError, None),
        (401, {"error": SECRET}, SetupError, None),
        (404, {}, SetupError, None),
    ],
)
def test_server_errors(server, status, payload, error, kind):
    server.reply = lambda body: (status, payload)
    with pytest.raises(error) as caught:
        ChatAdapter(server.url, "m").respond(VIEW)
    assert getattr(caught.value, "kind", None) == kind
    assert SECRET not in str(caught.value)
    assert len(server.requests) == 1


def test_reasoning_models_get_the_parameters_they_accept(server):
    ChatAdapter(server.url, "m", reasoning_effort="medium", max_tokens=99).respond(VIEW)
    body = server.requests[0][2]
    assert (body["reasoning_effort"], body["max_completion_tokens"]) == ("medium", 99)
    assert "temperature" not in body and "max_tokens" not in body
    with pytest.raises(SetupError, match="not both"):
        ChatAdapter(server.url, "m", reasoning_effort="low", temperature=0.0)


def test_settings_can_come_from_the_environment(server, tmp_path, monkeypatch):
    for name, value in {
        "BASE_URL": server.url, "MODEL": "from-env", "REASONING_EFFORT": "low",
        "API_KEY_ENV": "BENCH_KEY",
    }.items():
        monkeypatch.setenv(f"MISSINGNESS_{name}", value)
    monkeypatch.setenv("BENCH_KEY", SECRET)
    cases, out = tmp_path / "c.jsonl", tmp_path / "o.jsonl"
    main(["generate", "--family", "relations", "--seed", "1", "--out", str(cases)])
    main(["evaluate", "--cases", str(cases), "--adapter", "chat", "--out", str(out)])
    _, headers, body = server.requests[0]
    assert (body["model"], body["reasoning_effort"]) == ("from-env", "low")
    assert headers["Authorization"] == f"Bearer {SECRET}"
    assert SECRET not in out.read_text()


def test_concurrent_requests_keep_the_case_order(server, tmp_path):
    cases = tmp_path / "c.jsonl"
    main(["generate", "--family", "relations", "--seed", "1", "--out", str(cases)])
    server.reply = abstain
    outputs = []
    for n in ("1", "4"):
        out = tmp_path / f"{n}.jsonl"
        main(["evaluate", "--cases", str(cases), "--adapter", "chat", "--model", "m",
              "--base-url", server.url, "--concurrency", n, "--out", str(out)])
        outputs.append(out.read_text().split("\n")[1:])
    assert outputs[0] == outputs[1] and len(outputs[0]) == 16


def test_fatal_error_stops_pending_requests(server, tmp_path):
    cases, out = tmp_path / "c.jsonl", tmp_path / "o.jsonl"
    main(["generate", "--family", "relations", "--seed", "1", "--groups", "4", "--out", str(cases)])

    def refuse(body):
        time.sleep(0.05)
        return 401, {}

    server.reply = refuse
    with pytest.raises(SystemExit, match="authentication failed"):
        main(["evaluate", "--cases", str(cases), "--adapter", "chat", "--model", "m",
              "--base-url", server.url, "--concurrency", "2", "--out", str(out)])
    assert len(server.requests) < 10
    assert not out.exists()


def test_timeout_is_a_protocol_failure(server):
    def slow(body):
        time.sleep(0.5)
        return 200, completion("{}")

    server.reply = slow
    with pytest.raises(AdapterError) as caught:
        ChatAdapter(server.url, "m", timeout=0.1).respond(VIEW)
    assert caught.value.kind == "timeout"


@pytest.mark.parametrize(
    "url", ["localhost:1234", "file:///etc/passwd", "http://user:pw@host/v1", "http://h/v1?key=x"]
)
def test_unsafe_urls_are_refused(url):
    with pytest.raises(SetupError):
        ChatAdapter(url, "m")


def test_missing_key_is_reported(monkeypatch):
    monkeypatch.delenv("BENCH_KEY", raising=False)
    with pytest.raises(SetupError, match="BENCH_KEY"):
        ChatAdapter("http://localhost/v1", "m", api_key_env="BENCH_KEY")


def test_generate_evaluate_report(server, tmp_path, monkeypatch):
    monkeypatch.setenv("BENCH_KEY", SECRET)
    server.reply = abstain
    cases, chat, base, out = (tmp_path / n for n in ("c.jsonl", "chat.jsonl", "b.jsonl", "r.md"))
    main(["generate", "--family", "relations", "--seed", "1", "--out", str(cases)])
    args = ["evaluate", "--cases", str(cases), "--adapter", "chat", "--model", "m",
            "--base-url", server.url, "--api-key-env", "BENCH_KEY", "--out", str(chat)]
    main(args)
    assert SECRET not in chat.read_text()
    run = json.loads(chat.read_text().split("\n")[0])["run"]
    assert {"cases_sha256", "scorer_version", "started_at"} <= set(run)
    assert {"model", "temperature", "seed", "max_tokens", "system_prompt"} <= set(run["system"])

    main(["evaluate", "--cases", str(cases), "--adapter", "always_abstain", "--out", str(base)])
    main(["report", "--results", str(chat), str(base), "--out", str(out)])
    text = out.read_text()
    assert "| Metric | m | always_abstain |" in text
    assert "| Over-abstention ↓ | 100% (8/8) | 100% (8/8) |" in text

    with pytest.raises(SystemExit, match="exists"):
        main(args)
    chat.write_text("\n".join(chat.read_text().split("\n")[:5]) + "\n")
    with pytest.raises(SystemExit, match="incomplete"):
        main(["report", "--results", str(chat), "--out", str(out)])


def test_rescore_keeps_replies_and_failures(server, tmp_path):
    paths = {n: tmp_path / n for n in ("cases", "old", "new", "regraded", "again", "other")}
    main(["generate", "--family", "relations", "--seed", "1", "--out", str(paths["cases"])])
    server.reply = lambda body: abstain(body) if len(server.requests) > 1 else (500, {})
    main(["evaluate", "--cases", str(paths["cases"]), "--adapter", "chat", "--model", "m",
          "--base-url", server.url, "--out", str(paths["old"])])
    sent = len(server.requests)
    main(["rescore", "--results", str(paths["old"]), "--cases", str(paths["cases"]),
          "--out", str(paths["new"])])
    old, new = (paths[n].read_text().rstrip("\n").split("\n") for n in ("old", "new"))
    assert old[1:] == new[1:]  # same scorer, same cases
    assert json.loads(new[1])["failure"] == "api_error"
    assert json.loads(new[0])["run"]["rescored"]["changes"] == {}
    assert len(server.requests) == sent

    # Another gold standard for the same text needs the original cases as proof.
    lines = [json.loads(x) for x in paths["cases"].read_text().splitlines()]
    for line in lines:
        line["oracle"]["acceptable_actions"] = ["abstain"]
    paths["regraded"].write_text("".join(json.dumps(x) + "\n" for x in lines))
    args = ["rescore", "--results", str(paths["old"]), "--cases", str(paths["regraded"]),
            "--out", str(paths["again"])]
    with pytest.raises(SystemExit, match="--original-cases"):
        main(args)
    main([*args, "--original-cases", str(paths["cases"])])
    changes = json.loads(paths["again"].read_text().split("\n")[0])["run"]["rescored"]["changes"]
    assert changes["action_ok"]

    lines[0]["problem"]["facts"][0]["text"] = "Something else."
    paths["regraded"].write_text("".join(json.dumps(x) + "\n" for x in lines))
    args[-1] = str(paths["other"])
    with pytest.raises(SystemExit, match="different text"):
        main([*args, "--original-cases", str(paths["cases"])])
    assert not paths["other"].exists()


def test_unreachable_server_leaves_no_result_file(tmp_path):
    cases, out = tmp_path / "c.jsonl", tmp_path / "o.jsonl"
    main(["generate", "--family", "relations", "--seed", "1", "--out", str(cases)])
    with pytest.raises(SystemExit, match="cannot reach"):
        main(["evaluate", "--cases", str(cases), "--adapter", "chat", "--model", "m",
              "--base-url", "http://127.0.0.1:9/v1", "--out", str(out)])
    assert not out.exists()


def test_report_refuses_different_cases(tmp_path):
    results = []
    for seed in ("1", "2"):
        cases, out = tmp_path / f"c{seed}", tmp_path / f"o{seed}"
        main(["generate", "--family", "relations", "--seed", seed, "--out", str(cases)])
        main(["evaluate", "--cases", str(cases), "--adapter", "always_abstain", "--out", str(out)])
        results.append(str(out))
    with pytest.raises(SystemExit, match="same cases"):
        main(["report", "--results", *results, "--out", str(tmp_path / "r.md")])
