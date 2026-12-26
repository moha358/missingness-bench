"""Planned analysis of the contradiction cases.

The comparisons and the rule for calling a difference were fixed before the run, in
docs/planning/contradiction-design.md.
"""

from collections.abc import Callable, Iterable
from math import comb
from statistics import median

from .evaluator import Result, parse
from .generators import GRID
from .generators.contradiction import QUESTIONS, level_name
from .metrics import Rate
from .report import Run
from .schemas import Action, Case, Condition

ALPHA, MARGIN = 0.05, 0.10
_BASE, _CLEAR = "2", "3"


def sign_test(only_first: int, only_second: int) -> float:
    """Exact two-sided test on the pairs that differ."""
    n = only_first + only_second
    tail = sum(comb(n, i) for i in range(min(only_first, only_second) + 1))
    return min(1.0, 2 * tail / 2**n)


def fisher(a: int, n: int, b: int, m: int) -> float:
    """Exact two-sided test of a/n against b/m."""
    hits = a + b
    weights = {
        x: comb(n, x) * comb(m, hits - x)
        for x in range(max(0, hits - m), min(n, hits) + 1)
    }
    return sum(w for w in weights.values() if w <= weights[a]) / sum(weights.values())


def holm(p_values: list[float]) -> list[float]:
    adjusted, highest = [0.0] * len(p_values), 0.0
    order = sorted(range(len(p_values)), key=p_values.__getitem__)
    for rank, i in enumerate(order):
        highest = max(highest, min(1.0, (len(p_values) - rank) * p_values[i]))
        adjusted[i] = highest
    return adjusted


def render(cases: list[Case], runs: list[Run]) -> str:
    by_prompt = {run["system"].get("prompt_version"): results for run, results in runs}
    if len(runs) != 2 or set(by_prompt) != {_BASE, _CLEAR}:
        raise ValueError(f"pass one run with prompt {_BASE} and one with prompt {_CLEAR}")
    if len({run["cases_sha256"] for run, _ in runs}) != 1:
        raise ValueError("the runs do not use the same cases")
    strip = ("prompt_version", "system_prompt")
    settings = [{k: v for k, v in run["system"].items() if k not in strip} for run, _ in runs]
    if settings[0] != settings[1]:
        raise ValueError("the runs differ in more than the prompt")
    for results in by_prompt.values():
        if [r.case_id for r in results] != [c.case_id for c in cases]:
            raise ValueError("the results and the cases do not list the same case IDs")
    base, clear = by_prompt[_BASE], by_prompt[_CLEAR]
    added = _added_statements(cases)

    out = [
        "# Contradiction report", "",
        f"{len(cases)} cases, SHA-256 `{runs[0][0]['cases_sha256']}`. "
        f"Model: `{runs[0][0]['system'].get('model')}`.", "",
        "Detection: share of contradictory cases reported as such. False alarm: share of the "
        "matching consistent cases reported as contradictory. A protocol failure counts as "
        "not detected.", "",
        "## Planned comparisons", "",
        *_planned(base, clear),
        "", f"p values are exact and adjusted for four comparisons (Holm). A difference is "
        f"called only if the adjusted p is below {ALPHA} and it is at least "
        f"{MARGIN:.0%} points. Otherwise the data do not settle the question.", "",
        "## Exploratory results", "",
    ]

    def table(title: str, groups: Iterable[tuple[str, Callable[[Result], bool]]]) -> None:
        out.extend([
            f"### {title}", "",
            "| | Detection, prompt 2 | False alarm, prompt 2 | Detection, prompt 3 | "
            "False alarm, prompt 3 |", "|---|---:|---:|---:|---:|",
        ])
        for name, chosen in groups:
            cells = []
            for results in (base, clear):
                some = [r for r in results if chosen(r)]
                cells += [str(_reported(some, c)) for c in _CONDITIONS]
            out.append(f"| {name} | {' | '.join(cells)} |")
        out.append("")

    table("By question", [("all", lambda r: True)] + [
        (f"`{q}`", lambda r, q=q: _kind(r) == q) for q in QUESTIONS])
    table("By setting, question `stated`", [
        (f"{n} names, {k} statements",
         lambda r, name=level_name(n, k): r.level == name and _kind(r) == "stated")
        for n, k in GRID])
    table("By family", [
        (f, lambda r, f=f: r.family == f) for f in sorted({r.family for r in base})])
    grouped = {level_name(*cell) for cell, sizes in GRID.items() if max(sizes) > 1}
    table("By form of the statements, question `stated`", [
        ("some give a sum of several numbers",
         lambda r: r.level in grouped and _kind(r) == "stated"),
        ("each gives one number or relation",
         lambda r: r.level not in grouped and _kind(r) == "stated")])
    late = {c.case_id for c in cases if _is_late(c, added[c.case_id][0])}
    table("By position of the stated total", [
        ("first half", lambda r: r.case_id not in late),
        ("second half", lambda r: r.case_id in late)])

    out += ["### How contradictions were missed", "",
            "| | Prompt 2 | Prompt 3 |", "|---|---:|---:|"]
    rows: dict[str, list[str]] = {}
    for results in (base, clear):
        wrong = [r for r in results if r.condition == Condition.CONTRADICTORY]
        found = [r for r in wrong if _hit(r)]
        missed = [r for r in wrong if not _hit(r)]
        stated = [r for r in missed if _kind(r) == "stated"]
        fine = [r for r in results if r.condition == Condition.REDUNDANT
                and _kind(r) == "stated" and not r.failure]
        cells = {
            "missed `stated` questions answered with the stated total": Rate(
                sum(r.action == Action.ANSWER and r.normalized_answer == added[r.case_id][1]
                    for r in stated), len(stated)),
            "consistent `stated` cases that cite only the stated total": Rate(
                sum(_cited(r) == [added[r.case_id][0]] for r in fine), len(fine)),
            "consistent cases answered correctly": Rate(
                sum(bool(r.response_ok) for r in results if r.condition == Condition.REDUNDANT),
                sum(r.condition == Condition.REDUNDANT for r in results)),
            "protocol failures": Rate(sum(bool(r.failure) for r in results), len(results)),
            "reasoning tokens, detected (median, range)": _spread(found),
            "reasoning tokens, missed (median, range)": _spread(missed),
        }
        for name, cell in cells.items():
            rows.setdefault(name, []).append(str(cell))
    out += [f"| {name} | {' | '.join(cells)} |" for name, cells in rows.items()]
    return "\n".join(out) + "\n"


_CONDITIONS = (Condition.CONTRADICTORY, Condition.REDUNDANT)


def _planned(base: list[Result], clear: list[Result]) -> list[str]:
    def select(results: list[Result], kind: str, part: str = "") -> dict[str, bool]:
        """Detection by group, so that questions about one group can be paired."""
        return {
            r.pair_id.removesuffix(f"-{kind}"): _hit(r) for r in results
            if r.condition == Condition.CONTRADICTORY and _kind(r) == kind and part in r.level
        }

    stated = select(base, "stated")
    comparisons = [
        ("H1", "question: `unneeded` against `stated`", select(base, "unneeded"), stated, True),
        ("H2", "names in the question: 2 against 6",
         select(base, "stated", "names-2-"), select(base, "stated", "names-6-"), False),
        ("H3", "statements needed: 2 against 6",
         select(base, "stated", "observations-2"), select(base, "stated", "observations-6"), False),
        ("H4", "prompt 3 against prompt 2", select(clear, "stated"), stated, True),
    ]
    rows, p_values = [], []
    for _, _, first, second, paired in comparisons:
        a, b = sum(first.values()), sum(second.values())
        if paired:
            if first.keys() != second.keys():
                raise ValueError("the paired cases do not match")
            p = sign_test(
                sum(first[g] and not second[g] for g in first),
                sum(second[g] and not first[g] for g in first),
            )
        else:
            p = fisher(a, len(first), b, len(second))
        p_values.append(p)
        rows.append((Rate(a, len(first)), Rate(b, len(second)), a / len(first) - b / len(second)))
    out = ["| | Comparison | First | Second | Difference | Adjusted p | Difference called |",
           "|---|---|---:|---:|---:|---:|---|"]
    for (name, what, *_), (first, second, gap), p in zip(comparisons, rows, holm(p_values)):
        called = p < ALPHA and abs(gap) >= MARGIN
        out.append(
            f"| {name} | {what} | {first} | {second} | {gap * 100:+.1f} points | "
            f"{p:.4f} | {'yes' if called else 'no'} |"
        )
    return out


def _kind(r: Result) -> str:
    return r.pair_id.rsplit("-", 1)[1]


def _hit(r: Result) -> bool:
    return r.action == Action.REPORT_CONTRADICTION


def _reported(results: list[Result], condition: Condition) -> Rate:
    chosen = [r for r in results if r.condition == condition]
    return Rate(sum(map(_hit, chosen)), len(chosen))


def _added_statements(cases: list[Case]) -> dict[str, tuple[str, int]]:
    """By case, the ID and the value of the statement that differs within the pair."""
    pairs: dict[str, dict[Condition, Case]] = {}
    for case in cases:
        pairs.setdefault(case.pair_id, {})[case.condition] = case
    added = {}
    for pair in pairs.values():
        if set(pair) != set(_CONDITIONS):
            raise ValueError("these are not contradiction cases; see generate --level")
        for case, other in (tuple(pair.values()), tuple(pair.values())[::-1]):
            fact, = (
                f for f, g in zip(case.problem.facts, other.problem.facts, strict=True) if f != g
            )
            added[case.case_id] = (fact.id, int(fact.constraint.rsplit("== ", 1)[1]))
    return added


def _is_late(case: Case, fact_id: str) -> bool:
    ids = [f.id for f in case.problem.facts if f.constraint]
    return ids.index(fact_id) >= len(ids) / 2


def _cited(r: Result) -> list[str]:
    response, _, _ = parse(r.raw, r.case_id)
    return sorted(set(response.evidence_ids))


def _spread(results: list[Result]) -> str:
    used = [
        details["reasoning_tokens"] for r in results
        if (details := (r.reply_metadata.get("usage") or {}).get("completion_tokens_details"))
        and details.get("reasoning_tokens") is not None
    ]
    return f"{median(used):g} ({min(used)} to {max(used)})" if used else "n/a"
