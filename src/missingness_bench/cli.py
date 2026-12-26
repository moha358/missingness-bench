"""Command line interface."""

import argparse
import hashlib
import json
import os
import sys
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from . import contradictions, report
from .adapters import BASELINES, ChatAdapter, SetupError
from .evaluator import SCORER_VERSION, evaluate, rescore
from .generators import (
    CONTRADICTION_FAMILIES, FAMILIES, GRID, LEVELS, SPLITS, generate_contradiction_group,
    generate_group, generate_leveled_group,
)
from .prompt import PROMPT_VERSION, PROMPTS
from .schemas import Case
from .verify import verify


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="missingness-bench")
    commands = parser.add_subparsers(dest="command", required=True)

    p = commands.add_parser("generate", help="generate cases and check them against the oracle")
    p.add_argument("--family", choices=[*FAMILIES, "all"], default="all")
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--groups", type=int, default=1, help="counterfactual groups per family (and level)")
    p.add_argument(
        "--level", choices=["standard", *LEVELS, "all", "contradiction"], default="standard",
        help="difficulty setting; \"all\" runs through every leveled one, and "
        "\"contradiction\" through the grid of the contradiction experiment",
    )
    p.add_argument(
        "--split", choices=SPLITS, default="dev",
        help="names and sentences of leveled cases; use another --seed for eval",
    )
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
    chat.add_argument("--prompt-version", choices=PROMPTS, default=PROMPT_VERSION)
    chat.add_argument("--json-schema", action="store_true", help="ask for constrained output")
    chat.add_argument(
        "--api-key-env", default=os.environ.get("MISSINGNESS_API_KEY_ENV"),
        help="name of the environment variable with the key [MISSINGNESS_API_KEY_ENV]",
    )
    p.set_defaults(run=_evaluate)

    p = commands.add_parser("rescore", help="score stored replies again, without any requests")
    p.add_argument("--results", type=Path, required=True)
    p.add_argument("--cases", type=Path, required=True)
    p.add_argument(
        "--original-cases", type=Path,
        help="cases used for the run; needed when --cases has a different gold standard",
    )
    p.add_argument("--out", type=Path, required=True, help="must not exist yet")
    p.set_defaults(run=_rescore)

    p = commands.add_parser("report", help="compare runs over the same cases")
    p.add_argument("--results", type=Path, nargs="+", required=True)
    p.add_argument("--out", type=Path, required=True)
    p.set_defaults(run=_report)

    p = commands.add_parser(
        "contradictions", help="planned analysis of the contradiction experiment"
    )
    p.add_argument("--cases", type=Path, required=True)
    p.add_argument(
        "--results", type=Path, nargs=2, required=True, help="one run per prompt version"
    )
    p.add_argument("--out", type=Path, required=True)
    p.set_defaults(run=_contradictions)

    args = parser.parse_args(argv)
    try:
        args.run(args)
    except (SetupError, ValueError, OSError) as error:
        sys.exit(f"error: {error}")


def _generate(args: argparse.Namespace) -> None:
    if args.groups < 1:
        raise ValueError("--groups must be at least 1")
    families = list(FAMILIES) if args.family == "all" else [args.family]
    if args.level == "contradiction":
        if args.family == "all":
            families = list(CONTRADICTION_FAMILIES)
        return _write_cases(args.out, [
            verify(case)
            for family in families
            for cell in GRID
            for index in range(args.groups)
            for case in generate_contradiction_group(family, args.seed, index, cell, args.split)
        ])
    levels = list(LEVELS) if args.level == "all" else [args.level]
    if args.level == "standard" and args.split != "dev":
        raise ValueError("--split eval needs a leveled setting; see --level")
    cases = [
        verify(case)
        for family in families
        for level in levels
        for index in range(args.groups)
        for case in (
            generate_group(family, args.seed, index) if level == "standard"
            else generate_leveled_group(family, args.seed, index, level, args.split)
        )
    ]
    _write_cases(args.out, cases)


def _write_cases(path: Path, cases: list[Case]) -> None:
    data = "".join(case.model_dump_json() + "\n" for case in cases).encode()
    path.write_bytes(data)

    print(f"wrote {len(cases)} verified cases to {path}")
    for family, count in Counter(case.family for case in cases).items():
        print(f"  {family}: {count}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")


def _read_cases(path: Path) -> tuple[list[Case], dict[str, object]]:
    data = path.read_bytes()
    cases = [Case.model_validate_json(line) for line in data.splitlines()]
    if not cases:
        raise ValueError(f"{path} contains no cases")
    if len({c.case_id for c in cases}) != len(cases):
        raise ValueError(f"{path} contains duplicate case IDs")
    return cases, {
        "case_count": len(cases),
        "cases_sha256": hashlib.sha256(data).hexdigest(),
        "generator_versions": sorted({c.generator_version for c in cases}),
        "oracle_versions": sorted({c.oracle.oracle_version for c in cases if c.oracle}),
        "scorer_version": SCORER_VERSION,
    }


def _evaluate(args: argparse.Namespace) -> None:
    cases, versions = _read_cases(args.cases)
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
            api_key_env=args.api_key_env, prompt_version=args.prompt_version,
        )
    else:
        adapter = BASELINES[args.adapter]()
    run = {
        **versions,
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


def _rescore(args: argparse.Namespace) -> None:
    cases, versions = _read_cases(args.cases)
    run, previous = report.load(args.results)
    if run["cases_sha256"] != versions["cases_sha256"]:
        # Case IDs do not depend on the content, so compare what the system was shown.
        if not args.original_cases:
            raise ValueError("the run used other cases; pass them with --original-cases")
        original, used = _read_cases(args.original_cases)
        if used["cases_sha256"] != run["cases_sha256"]:
            raise ValueError("--original-cases is not the file used for the run")
        if [c.model_view() for c in original] != [c.model_view() for c in cases]:
            raise ValueError("the cases show different text, so the replies do not apply")
    if [r.case_id for r in previous] != [c.case_id for c in cases]:
        raise ValueError("the results and the cases do not list the same case IDs")

    results = [rescore(case, old) for case, old in zip(cases, previous, strict=True)]
    fields = ("failure", "action_ok", "response_ok", "answer_ok", "missing_match", "conditional_ok")
    changes = {
        field: [
            {"case_id": new.case_id, "before": getattr(old, field), "after": getattr(new, field)}
            for old, new in zip(previous, results, strict=True)
            if getattr(old, field) != getattr(new, field)
        ]
        for field in fields
    }
    run = {
        **run, **versions,
        "rescored": {
            "at": datetime.now(UTC).isoformat(timespec="seconds"),
            "from_results_sha256": hashlib.sha256(args.results.read_bytes()).hexdigest(),
            "from_cases_sha256": run["cases_sha256"],
            "from_scorer_version": run["scorer_version"],
            "from_oracle_versions": run["oracle_versions"],
            "changes": {field: found for field, found in changes.items() if found},
        },
    }
    with args.out.open("x", encoding="utf-8") as out:
        out.write(json.dumps({"run": run}, ensure_ascii=False) + "\n")
        out.writelines(result.model_dump_json() + "\n" for result in results)
    print(f"wrote {len(results)} rescored results to {args.out}")
    for field, found in changes.items():
        print(f"  {field}: {len(found)} changed")


def _report(args: argparse.Namespace) -> None:
    text = report.render([report.load(path) for path in args.results])
    args.out.write_text(text, encoding="utf-8")
    print(f"wrote {args.out}")


def _contradictions(args: argparse.Namespace) -> None:
    cases, versions = _read_cases(args.cases)
    runs = [report.load(path) for path in args.results]
    if any(run["cases_sha256"] != versions["cases_sha256"] for run, _ in runs):
        raise ValueError("the runs used other cases")
    args.out.write_text(contradictions.render(cases, runs), encoding="utf-8")
    print(f"wrote {args.out}")
