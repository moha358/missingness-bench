"""Apply the v0.1 acceptance criteria to one run of each model.

Usage: uv run python scripts/final_check.py FIRST SECOND

The criteria were fixed before the run: docs/planning/v0.1-final-check.md.
"""

import sys
from pathlib import Path

from missingness_bench.contradictions import ALPHA, holm, sign_test
from missingness_bench.metrics import Rate
from missingness_bench.report import load
from missingness_bench.schemas import Action

MAX_FAILURES, MIN_ACCURACY = 0.01, 0.95


def main(first_path: str, second_path: str) -> None:
    runs = [load(Path(p)) for p in (first_path, second_path)]
    if len({run["cases_sha256"] for run, _ in runs}) != 1:
        raise ValueError("the runs do not use the same cases")
    if len({run["system"]["prompt_version"] for run, _ in runs}) != 1:
        raise ValueError("the runs do not use the same prompt")
    first, second = (results for _, results in runs)
    if [r.case_id for r in first] != [r.case_id for r in second]:
        raise ValueError("the runs do not list the same case IDs")

    for run, results in runs:
        failed = sum(bool(r.failure) for r in results)
        known = [bool(r.answer_ok) for r in results if r.decidability.value == "unique"]
        print(run["system"]["model"])
        print("  A1 protocol failures", Rate(failed, len(results)),
              "pass" if failed / len(results) <= MAX_FAILURES else "FAIL")
        print("  A2 answer accuracy", Rate(sum(known), len(known)),
              "pass" if sum(known) / len(known) >= MIN_ACCURACY else "FAIL")

    checks = [
        ("B1 contradictions reported", "contradictory",
         lambda r: r.action == Action.REPORT_CONTRADICTION),
        ("B2 missing facts, exact set", "multiple", lambda r: bool(r.missing_match)),
    ]
    rows = []
    for name, kind, good in checks:
        pairs = [(good(a), good(b)) for a, b in zip(first, second, strict=True)
                 if a.decidability.value == kind]
        a, b = (sum(p[i] for p in pairs) for i in (0, 1))
        only = (sum(x and not y for x, y in pairs), sum(y and not x for x, y in pairs))
        rows.append((name, a, b, len(pairs), only, sign_test(*only)))
    for (name, a, b, n, only, _), p in zip(rows, holm([r[-1] for r in rows])):
        verdict = "confirmed" if a > b and p < ALPHA else "NOT confirmed"
        print(f"{name}: {Rate(a, n)} against {Rate(b, n)}, only one right {only}, "
              f"adjusted p {p:.2g}: {verdict}")


if __name__ == "__main__":
    main(*sys.argv[1:])
