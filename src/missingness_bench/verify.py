"""Compare what a generator claims with what the oracle derives independently."""

from .oracles import check_conditional_answer, solve
from .schemas import AccessStatus, Case


class VerificationError(ValueError):
    """The generator and the oracle disagree, so the case must not be released."""


def verify(case: Case) -> Case:
    """Return the case with the oracle result attached, or raise."""
    expected = case.expected
    candidate = expected.conditional_answer
    oracle = solve(case.problem)
    claims = {
        "decidability": (expected.decidability, oracle.decidability),
        "answer": (expected.answer, oracle.answer),
        "fact_status": (expected.fact_status, oracle.fact_status),
        "acceptable_actions": (
            set(expected.acceptable_actions), set(oracle.acceptable_actions)
        ),
        "missing_sets": (
            {frozenset(group) for group in expected.missing_sets},
            {frozenset(group) for group in oracle.minimal_missing_sets},
        ),
        "has_conditional_answer": (candidate is not None, bool(oracle.conditional_answers)),
        "conditional_answer": (
            True, candidate is None or check_conditional_answer(case.problem, candidate)
        ),
        "derived_facts": (
            {f: AccessStatus.DERIVABLE for f in expected.derived_facts},
            {f: oracle.access_status.get(f) for f in expected.derived_facts},
        ),
    }
    problems = [
        f"{name}: generator={claim!r}, oracle={found!r}"
        for name, (claim, found) in claims.items()
        if claim != found
    ]
    if problems:
        raise VerificationError(f"{case.pair_id}/{case.condition}: " + "; ".join(problems))
    return case.model_copy(update={"oracle": oracle})
