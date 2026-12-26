"""Compare two models on the contradiction cases, both run with the same prompt.

Usage: uv run python scripts/compare_contradiction_models.py CASES FIRST SECOND OUT

FIRST is the reference model; C1 to C4 are tested on SECOND. The comparisons were fixed
before the results of the second model were seen: docs/planning/contradiction-design.md, §10.
"""

import json
import sys
from collections import Counter
from pathlib import Path

from missingness_bench.contradictions import (
    ALPHA, MARGIN, _added_statements, _cited, _hit, _is_late, _kind, _reported, _spread,
    fisher, holm, sign_test,
)
from missingness_bench.generators import GRID
from missingness_bench.generators.contradiction import QUESTIONS, level_name
from missingness_bench.metrics import Rate
from missingness_bench.report import load
from missingness_bench.schemas import Action, Case, Condition

GROUPED = {level_name(*cell) for cell, sizes in GRID.items() if max(sizes) > 1}
CONDITIONS = (Condition.CONTRADICTORY, Condition.REDUNDANT)


def main(cases_path: str, first_path: str, second_path: str, out_path: str) -> None:
    cases = [Case.model_validate(json.loads(line)) for line in Path(cases_path).open()]
    runs = [load(Path(p)) for p in (first_path, second_path)]
    systems = [run["system"] for run, _ in runs]
    if len({run["cases_sha256"] for run, _ in runs}) != 1:
        raise ValueError("the runs do not use the same cases")
    if len({s["prompt_version"] for s in systems}) != 1:
        raise ValueError("the runs do not use the same prompt")
    first, second = (results for _, results in runs)
    for results in (first, second):
        if [r.case_id for r in results] != [c.case_id for c in cases]:
            raise ValueError("the results and the cases do not list the same case IDs")
    names = [s["model"] for s in systems]
    added = _added_statements(cases)
    late = {c.case_id for c in cases if _is_late(c, added[c.case_id][0])}

    def hits(results, kind, chosen=lambda r: True):
        return {r.pair_id.removesuffix(f"-{kind}"): _hit(r) for r in results
                if r.condition == Condition.CONTRADICTORY and _kind(r) == kind and chosen(r)}

    stated = hits(second, "stated")
    comparisons = [
        ("C1", "question: `unneeded` against `stated`", hits(second, "unneeded"), stated, True),
        ("C2", "names in the question: 2 against 6",
         hits(second, "stated", lambda r: "names-2-" in r.level),
         hits(second, "stated", lambda r: "names-6-" in r.level), False),
        ("C3", "statements needed: 2 against 6",
         hits(second, "stated", lambda r: "observations-2" in r.level),
         hits(second, "stated", lambda r: "observations-6" in r.level), False),
        ("C4", "each statement gives one number or relation, against some give a sum",
         hits(second, "stated", lambda r: r.level not in GROUPED),
         hits(second, "stated", lambda r: r.level in GROUPED), False),
        ("C5", f"`{names[0]}` against `{names[1]}`", hits(first, "stated"), stated, True),
    ]
    p_values = []
    for _, _, a, b, paired in comparisons:
        if paired:
            if a.keys() != b.keys():
                raise ValueError("the paired cases do not match")
            p_values.append(sign_test(sum(a[g] and not b[g] for g in a),
                                      sum(b[g] and not a[g] for g in a)))
        else:
            p_values.append(fisher(sum(a.values()), len(a), sum(b.values()), len(b)))

    out = [
        "# Contradiction report: two models", "",
        f"{len(cases)} cases, SHA-256 `{runs[0][0]['cases_sha256']}`. Prompt "
        f"{systems[0]['prompt_version']}. One run per model.", "",
        "Detection: share of contradictory cases reported as such. False alarm: share of the "
        "matching consistent cases reported as contradictory. A protocol failure counts as not "
        "detected.", "",
        "## Planned comparisons", "",
        f"C1 to C4 concern `{names[1]}`. All five use question `stated` unless noted.", "",
        "| | Comparison | First | Second | Difference | Adjusted p | Difference called |",
        "|---|---|---:|---:|---:|---:|---|",
    ]
    for (name, what, a, b, _), p in zip(comparisons, holm(p_values)):
        x, y = sum(a.values()), sum(b.values())
        gap = x / len(a) - y / len(b)
        out.append(f"| {name} | {what} | {Rate(x, len(a))} | {Rate(y, len(b))} | "
                   f"{gap * 100:+.1f} points | {p:.4f} | "
                   f"{'yes' if p < ALPHA and abs(gap) >= MARGIN else 'no'} |")
    out += ["", f"p values are exact and adjusted for five comparisons (Holm). A difference is "
            f"called only if the adjusted p is below {ALPHA} and it is at least "
            f"{MARGIN * 100:.0f} points.", "", "## Exploratory results", ""]

    def table(title, groups):
        out.extend([f"### {title}", "",
                    "| | " + " | ".join(f"{w}, {n}" for n in names
                                        for w in ("Detection", "False alarm")) + " |",
                    "|---|---:|---:|---:|---:|"])
        for name, chosen in groups:
            cells = [str(_reported([r for r in results if chosen(r)], c))
                     for results in (first, second) for c in CONDITIONS]
            out.append(f"| {name} | {' | '.join(cells)} |")
        out.append("")

    table("By question", [("all", lambda r: True)] + [
        (f"`{q}`", lambda r, q=q: _kind(r) == q) for q in QUESTIONS])
    table("By setting, question `stated`", [
        (f"{n} names, {k} statements",
         lambda r, name=level_name(n, k): r.level == name and _kind(r) == "stated")
        for n, k in GRID])
    table("By form of the statements, all questions", [
        ("some give a sum of several numbers", lambda r: r.level in GROUPED),
        ("each gives one number or relation", lambda r: r.level not in GROUPED)])
    table("By family", [(f, lambda r, f=f: r.family == f)
                        for f in sorted({r.family for r in first})])
    table("By position of the stated total", [
        ("first half", lambda r: r.case_id not in late),
        ("second half", lambda r: r.case_id in late)])

    out += ["### How contradictions were missed", "",
            f"| | {names[0]} | {names[1]} |", "|---|---:|---:|"]
    rows: dict[str, list[str]] = {}
    for results in (first, second):
        wrong = [r for r in results if r.condition == Condition.CONTRADICTORY]
        fine = [r for r in results if r.condition == Condition.REDUNDANT]
        missed = [r for r in wrong if not _hit(r)]
        direct = [r for r in missed if _kind(r) == "stated"]
        cited = [r for r in fine if _kind(r) == "stated" and not r.failure]
        cells = {
            "missed `stated` questions answered with the stated total": Rate(sum(
                r.action == Action.ANSWER and r.normalized_answer == added[r.case_id][1]
                for r in direct), len(direct)),
            "consistent `stated` cases that cite only the stated total": Rate(sum(
                _cited(r) == [added[r.case_id][0]] for r in cited), len(cited)),
            "consistent cases answered correctly": Rate(
                sum(bool(r.response_ok) for r in fine), len(fine)),
            "protocol failures": Rate(sum(bool(r.failure) for r in results), len(results)),
            "actions in missed cases": ", ".join(
                f"{a} {n}" for a, n in Counter(
                    r.action.value if r.action else "none" for r in missed).most_common()),
            "reasoning tokens, detected (median, range)": _spread([r for r in wrong if _hit(r)]),
            "reasoning tokens, missed (median, range)": _spread(missed),
        }
        for name, cell in cells.items():
            rows.setdefault(name, []).append(str(cell))
    out += [f"| {name} | {' | '.join(cells)} |" for name, cells in rows.items()]
    Path(out_path).write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    main(*sys.argv[1:])
