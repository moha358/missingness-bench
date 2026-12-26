"""Command line interface."""

import argparse
import hashlib
import json
import os
import sys
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from . import report
from .adapters import BASELINES, ChatAdapter, SetupError
from .evaluator import SCORER_VERSION, evaluate
from .generators import FAMILIES, generate_group
from .schemas import Case
from .verify import verify


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="missingness-bench")
    commands = parser.add_subparsers(dest="command", required=True)

    p = commands.add_parser("generate", help="generate cases and check them against the oracle")
    p.add_argument("--family", choices=[*FAMILIES, "all"], default="all")
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--groups", type=int, default=1, help="counterfactual groups per family")
    p.add_argument("--out", type=Path, required=True)
    p.set_defaults(run=_generate)

    p = commands.add_parser("evaluate", help="run one system on the cases and score it")
    p.add_argument("--cases", type=Path, required=True)
    p.add_argument("--out", type=Path, required=True, help="must not exist yet")
    p.add_argument("--adapter", choices=[*BASELINES, "chat"], required=True)
    chat = p.add_argument_group(
        "chat adapter (OpenAI-compatible server)",
        "Options marked [VARIABLE] default to that environment variable; see .env.example.",
    )
    chat.add_argument(
        "--base-url", default=os.environ.get("MISSINGNESS_BASE_URL"),
        help="for example http://localhost:11434/v1 [MISSINGNESS_BASE_URL]",
    )
    chat.add_argument(
        "--model", default=os.environ.get("MISSINGNESS_MODEL"), help="[MISSINGNESS_MODEL]"
    )
    chat.add_argument("--temperature", type=float, help="default 0, unless reasoning")
    chat.add_argument(
        "--reasoning-effort", default=os.environ.get("MISSINGNESS_REASONING_EFFORT"),
        help="for reasoning models, such as low or medium [MISSINGNESS_REASONING_EFFORT]",
    )
    chat.add_argument("--seed", type=int, default=0)
    chat.add_argument(
        "--max-tokens", type=int, default=8192, help="per case, including reasoning"
    )
    chat.add_argument("--timeout", type=float, default=300.0, help="seconds per case")
    chat.add_argument("--concurrency", type=int, default=1, help="requests at the same time")
    chat.add_argument("--json-schema", action="store_true", help="ask for constrained output")
    chat.add_argument(
        "--api-key-env", default=os.environ.get("MISSINGNESS_API_KEY_ENV"),
        help="name of the environment variable with the key [MISSINGNESS_API_KEY_ENV]",
    )
    p.set_defaults(run=_evaluate)

    p = commands.add_parser("report", help="compare runs over the same cases")
    p.add_argument("--results", type=Path, nargs="+", required=True)
    p.add_argument("--out", type=Path, required=True)
    p.set_defaults(run=_report)

    args = parser.parse_args(argv)
    try:
        args.run(args)
    except (SetupError, ValueError, OSError) as error:
        sys.exit(f"error: {error}")


def _generate(args: argparse.Namespace) -> None:
    if args.groups < 1:
        raise ValueError("--groups must be at least 1")
    families = list(FAMILIES) if args.family == "all" else [args.family]
    cases = [
        verify(case)
        for family in families
        for index in range(args.groups)
        for case in generate_group(family, args.seed, index)
    ]
    data = "".join(case.model_dump_json() + "\n" for case in cases).encode()
    args.out.write_bytes(data)

    print(f"wrote {len(cases)} verified cases to {args.out}")
    for family, count in Counter(case.family for case in cases).items():
        print(f"  {family}: {count}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


def _evaluate(args: argparse.Namespace) -> None:
    data = args.cases.read_bytes()
    cases = [Case.model_validate_json(line) for line in data.splitlines()]
    if not cases:
        raise ValueError(f"{args.cases} contains no cases")
    concurrency = 1
    if args.adapter == "chat":
        concurrency = args.concurrency
        if concurrency < 1:
            raise ValueError("--concurrency must be at least 1")
        if not args.base_url or not args.model:
            raise ValueError("the chat adapter needs --base-url and --model")
        adapter = ChatAdapter(
            args.base_url, args.model, temperature=args.temperature,
            reasoning_effort=args.reasoning_effort, seed=args.seed,
            max_tokens=args.max_tokens, timeout=args.timeout, json_schema=args.json_schema,
            api_key_env=args.api_key_env,
        )
    else:
        adapter = BASELINES[args.adapter]()
    run = {
        "case_count": len(cases),
        "cases_sha256": hashlib.sha256(data).hexdigest(),
        "generator_versions": sorted({c.generator_version for c in cases}),
        "oracle_versions": sorted({c.oracle.oracle_version for c in cases if c.oracle}),
        "scorer_version": SCORER_VERSION,
        "started_at": datetime.now(UTC).isoformat(timespec="seconds"),
        "system": adapter.metadata(),
    }
    failures = 0
    # "x" protects earlier results, which may have been slow or costly to obtain.
    with args.out.open("x", encoding="utf-8") as out:
        out.write(json.dumps({"run": run}, ensure_ascii=False) + "\n")
        done = 0
        try:
            for done, result in enumerate(
                evaluate(cases, adapter, concurrency=concurrency), 1
            ):
                out.write(result.model_dump_json() + "\n")
                out.flush()
                failures += result.failure is not None
                if done % 20 == 0 and args.adapter == "chat":
                    print(f"{done}/{len(cases)}", file=sys.stderr)
        except SetupError:
            if not done:
                args.out.unlink()  # nothing was measured
            raise
    print(f"wrote {len(cases)} results to {args.out} ({failures} protocol failures)")


def _report(args: argparse.Namespace) -> None:
    text = report.render([report.load(path) for path in args.results])
    args.out.write_text(text, encoding="utf-8")
    print(f"wrote {args.out}")
