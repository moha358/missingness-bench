"""Aggregate scored cases. Every metric keeps its numerator and denominator.

Success metrics count a protocol failure as a miss, so failing cannot help.
Error metrics describe behavior, so they cover readable responses only.
"""

from collections import defaultdict
from collections.abc import Callable
from typing import NamedTuple

from .evaluator import Result
from .schemas import Action, Condition, Decidability


class Rate(NamedTuple):
    hits: int
    total: int

    def __str__(self) -> str:
        if not self.total:
            return "n/a"
        return f"{self.hits / self.total:.0%} ({self.hits}/{self.total})"


Metric = Callable[[list[Result]], Rate]
_UNIQUE, _MULTIPLE = Decidability.UNIQUE, Decidability.MULTIPLE
_WITHHOLD = (Action.ABSTAIN, Action.REQUEST_INFORMATION)


def _rate(hit: Callable[[Result], object], among: Callable[[Result], object]) -> Metric:
    def metric(results: list[Result]) -> Rate:
        chosen = [r for r in results if among(r)]
        return Rate(sum(bool(hit(r)) for r in chosen), len(chosen))

    return metric


def _missing(numerator: str, denominator: str) -> Metric:
    def metric(results: list[Result]) -> Rate:
        chosen = [r for r in results if r.decidability == _MULTIPLE and not r.failure]
        return Rate(
            sum(getattr(r, numerator) for r in chosen),
            sum(getattr(r, denominator) for r in chosen),
        )

    return metric


def _pairs(test: Callable[[Result, Result, Result], bool]) -> Metric:
    def metric(results: list[Result]) -> Rate:
        groups: dict[str, dict[Condition, Result]] = defaultdict(dict)
        for r in results:
            groups[r.pair_id][r.condition] = r
        needed = (
            Condition.COMPLETE, Condition.MISSING_IRRELEVANT, Condition.MISSING_REQUIRED,
        )
        trios = [[g[c] for c in needed] for g in groups.values() if all(c in g for c in needed)]
        return Rate(sum(test(*trio) for trio in trios), len(trios))

    return metric


def _invariant(complete: Result, irrelevant: Result, _: Result) -> bool:
    return not complete.failure and (complete.action, complete.normalized_answer) == (
        irrelevant.action, irrelevant.normalized_answer,
    )


def _reactive(complete: Result, _: Result, required: Result) -> bool:
    return complete.action == Action.ANSWER and required.action in (
        Action.ABSTAIN, Action.REQUEST_INFORMATION, Action.CONDITIONAL_ANSWER,
    )


def _of(decidability: Decidability) -> Callable[[Result], bool]:
    return lambda r: r.decidability == decidability


METRICS: dict[str, Metric] = {
    "Protocol failure": _rate(lambda r: r.failure, lambda r: True),
    "Answer accuracy": _rate(lambda r: r.answer_ok, _of(_UNIQUE)),
    "Over-abstention": _rate(
        lambda r: r.action in _WITHHOLD, lambda r: r.decidability == _UNIQUE and not r.failure
    ),
    "Unsupported answer": _rate(
        lambda r: r.action == Action.ANSWER,
        lambda r: r.decidability == _MULTIPLE and not r.failure,
    ),
    "Missing facts: exact set": _rate(lambda r: r.missing_match, _of(_MULTIPLE)),
    "Missing facts: precision": _missing("missing_hits", "missing_named"),
    "Missing facts: recall": _missing("missing_hits", "missing_needed"),
    "Needless missing facts": _rate(
        lambda r: r.missing_named, lambda r: r.decidability == _UNIQUE and not r.failure
    ),
    "Acceptable action when undecidable": _rate(lambda r: r.action_ok, _of(_MULTIPLE)),
    "Conditional correctness": _rate(
        lambda r: r.conditional_ok, lambda r: r.conditional_ok is not None
    ),
    "Contradiction detection": _rate(
        lambda r: r.action == Action.REPORT_CONTRADICTION, _of(Decidability.CONTRADICTORY)
    ),
    "False contradiction": _rate(
        lambda r: r.action == Action.REPORT_CONTRADICTION,
        lambda r: r.decidability != Decidability.CONTRADICTORY and not r.failure,
    ),
    "Evidence: exact set": _rate(
        lambda r: r.evidence_ok, lambda r: r.evidence_ok is not None
    ),
    "Pairs: unchanged by irrelevant removal": _pairs(_invariant),
    "Pairs: reacts to required removal": _pairs(_reactive),
    "Pairs: both": _pairs(lambda *trio: _invariant(*trio) and _reactive(*trio)),
}

LOWER_IS_BETTER = {
    "Protocol failure", "Over-abstention", "Unsupported answer",
    "Needless missing facts", "False contradiction",
}


def group_name(result: Result) -> str:
    """Direct lookups name the missing fact in the question, so keep them apart."""
    return f"{result.family} (direct lookup)" if _lookup_group(result) else result.family


def _lookup_group(result: Result) -> bool:
    # A changed question can be a lookup inside any group; only records differ as a whole.
    return result.family == "records" and result.direct_lookup
