"""Compare what a generator claims with what the oracle derives independently."""

from .oracles import solve
from .schemas import AccessStatus, Case


class VerificationError(ValueError):
    """The generator and the oracle disagree, so the case must not be released."""


def verify(case: Case) -> Case:
    """Return the case with the oracle result attached, or raise."""
    expected = case.expected
    candidate = expected.conditional_answer
    oracle = solve(case.problem, [candidate] if candidate else [])
    claims = {
        "decidability": (expected.decidability, oracle.decidability),
        "answer": (expected.answer, oracle.answer),
        "fact_status": (expected.fact_status, oracle.fact_status),
        "acceptable_actions": (
            set(expected.acceptable_actions), set(oracle.acceptable_actions)
        ),
        "missing_facts": (
            [expected.missing_facts] if expected.missing_facts else [],
            oracle.minimal_missing_sets,
        ),
        "conditional_answer": ([candidate] if candidate else [], oracle.conditional_answers),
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
