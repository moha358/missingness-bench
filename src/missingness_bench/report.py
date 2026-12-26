"""Markdown report comparing one or more runs over the same cases."""

import json
from collections import Counter
from collections.abc import Iterable
from pathlib import Path
from typing import Any

from .evaluator import Result
from .metrics import LOWER_IS_BETTER, METRICS, Rate, group_name
from .schemas import Condition

Run = tuple[dict[str, Any], list[Result]]


def load(path: Path) -> Run:
    # Not splitlines(): model output may contain other Unicode line separators.
    lines = path.read_text(encoding="utf-8").rstrip("\n").split("\n")
    run = json.loads(lines[0])["run"]
    results = [Result.model_validate_json(line) for line in lines[1:]]
    if len(results) != run["case_count"]:
        raise ValueError(f"{path} is incomplete: {len(results)} of {run['case_count']} cases")
    return run, results


def render(runs: list[Run]) -> str:
    if len({run["cases_sha256"] for run, _ in runs}) != 1:
        raise ValueError("the runs do not use the same cases")
    first, results = runs[0]
    names = _names([run for run, _ in runs])
    groups = sorted({group_name(r) for r in results})
    out = [
        "# Missingness Bench report", "",
        f"{first['case_count']} cases, SHA-256 `{first['cases_sha256']}`.", "",
        "There is deliberately no single score. Metrics marked ↓ are errors, so lower is better. "
        "Small samples do not support general claims about a model.", "",
        "## Metrics by family", "",
    ]
    for group in groups:
        out += [f"### {group}", "", *_table("Metric", names, (
            (
                name + (" ↓" if name in LOWER_IS_BETTER else ""),
                [str(metric(_select(rs, group))) for _, rs in runs],
            )
            for name, metric in METRICS.items()
        ))]
    out += ["## Acceptable responses by condition", "",
            "The action is acceptable and any answer, formula or requested facts are right. "
            "Abstaining carries no such content, so see the missing-fact metrics as well.", ""]
    for group in groups:
        out += [f"### {group}", "", *_table("Condition", names, (
            (
                f"`{condition}`",
                [
                    str(Rate(sum(bool(r.response_ok) for r in rs), len(rs)))
                    for rs in (
                        [r for r in _select(rs, group) if r.condition == condition]
                        for _, rs in runs
                    )
                ],
            )
            for condition in Condition
            if any(r.condition == condition for r in _select(results, group))
        ))]
    if any(r.level for r in results):
        out += _levels(runs, names, groups)
    out += ["## Runs", ""]
    for name, (run, rs) in zip(names, runs):
        failures = Counter(r.failure for r in rs if r.failure)
        settings = {k: v for k, v in run.items() if k not in ("case_count", "cases_sha256")}
        out += [
            f"### {name}", "",
            f"Protocol failures: {dict(failures) or 'none'}", "",
            "```json", json.dumps(settings, indent=2, ensure_ascii=False), "```", "",
        ]
    return "\n".join(out)


BY_LEVEL = (
    "Answer accuracy", "Unsupported answer", "Missing facts: exact set",
    "Conditional correctness", "Contradiction detection", "Evidence: sufficient",
)


def _levels(runs: list[Run], names: list[str], groups: list[str]) -> list[str]:
    out = ["## By difficulty", "",
           "Each setting changes one thing about `base`. \"Right\" is the share of cases in "
           "which the action is acceptable and its content correct.", ""]
    levels = list(dict.fromkeys(r.level for r in runs[0][1]))
    columns = ["Right", *(n + (" ↓" if n in LOWER_IS_BETTER else "") for n in BY_LEVEL)]
    for name, (_, results) in zip(names, runs):
        for group in groups:
            rows = []
            for level in levels:
                rs = [r for r in _select(results, group) if r.level == level]
                right = Rate(sum(bool(r.response_ok) for r in rs), len(rs))
                rows.append((
                    f"`{level or 'standard'}`",
                    [str(right), *(str(METRICS[n](rs)) for n in BY_LEVEL)],
                ))
            out += [f"### {name}: {group}", "", *_table("Setting", columns, rows)]
    return out


def _select(results: list[Result], group: str) -> list[Result]:
    return [r for r in results if group_name(r) == group]


def _names(runs: list[dict[str, Any]]) -> list[str]:
    names = [run["system"].get("model") or run["system"]["adapter"] for run in runs]
    return [
        f"{name} #{names[: i + 1].count(name)}" if names.count(name) > 1 else name
        for i, name in enumerate(names)
    ]


def _table(head: str, names: list[str], rows: Iterable[tuple[str, list[str]]]) -> list[str]:
    return [
        f"| {head} | {' | '.join(names)} |",
        "|---|" + "---:|" * len(names),
        *(f"| {label} | {' | '.join(cells)} |" for label, cells in rows),
        "",
    ]
