"""Deterministic scoring. No language model takes part in any metric."""

import re
from collections.abc import Iterable, Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

from pydantic import BaseModel, ValidationError

from .adapters import Adapter, AdapterError
from .oracles import check_conditional_answer
from .schemas import Action, Case, Condition, Decidability, ModelResponse, Variable

SCORER_VERSION = "0.4.0"

_FENCE = re.compile(r"```(?:json)?\s*\n(.*)\n\s*```", re.DOTALL)
_INTEGER = re.compile(r"-?[0-9]{1,18}")


class Result(BaseModel):
    """One scored case. Scores that do not apply to the case are None."""

    case_id: str
    pair_id: str
    family: str
    condition: Condition
    level: str | None = None
    decidability: Decidability
    direct_lookup: bool
    raw: str | None = None
    reply_metadata: dict[str, Any] = {}
    failure: str | None = None
    """Kind of protocol failure: the response could not be scored."""
    failure_detail: str | None = None
    action: Action | None = None
    normalized_answer: int | str | None = None

    action_ok: bool | None = None
    """Policy: the action is acceptable. Says nothing about its content."""
    response_ok: bool | None = None
    """The action is acceptable and what it delivers is right."""
    answer_ok: bool | None = None
    missing_match: bool | None = None
    """Recognition: a minimal missing set was named exactly, whatever the action."""
    missing_hits: int = 0
    missing_named: int = 0
    missing_needed: int = 0
    conditional_ok: bool | None = None
    evidence_sufficient: bool | None = None
    """The cited observations include a complete minimal set."""
    evidence_minimal: bool | None = None
    """They are exactly such a set, background aside."""
    evidence_unknown: int = 0
    """Number of cited IDs that do not exist in the case."""
    stray_assertion: bool | None = None
    """An answer was given although another action was chosen."""


def parse(text: str, case_id: str) -> tuple[ModelResponse | None, str | None, str | None]:
    """Return (response, failure kind, detail). One code fence around the JSON is allowed.

    With ``inconsistent_fields`` the response is returned too, so that a stray
    assertion can still be counted.
    """
    text = text.strip()
    if fenced := _FENCE.fullmatch(text):
        text = fenced[1]
    try:
        response = ModelResponse.model_validate_json(text)
    except ValidationError as error:
        first = error.errors(include_url=False, include_input=False)[0]
        kind = "invalid_json" if first["type"] == "json_invalid" else "invalid_schema"
        where = ".".join(map(str, first["loc"]))
        return None, kind, f"{where}: {first['msg']}".lstrip(": ")
    if response.case_id != case_id:
        return None, "wrong_case_id", None
    if detail := response.inconsistency():
        return response, "inconsistent_fields", detail
    return response, None, None


def normalize(value: int | str | None) -> int | str | None:
    """Reduce equivalent spellings of an answer to one value.

    Questions ask for a bare integer, so units are not removed: a wrong unit must
    not be accepted.
    """
    if value is None or isinstance(value, int):
        return value
    text = " ".join(value.split())
    if _INTEGER.fullmatch(text):
        return int(text)
    return text.casefold().removeprefix("the ").removesuffix(".")


def ids_to_symbols(formula: str, variables: list[Variable]) -> str:
    """Read ``count(N)`` as ``N``: the catalog lists both names for the same fact."""
    symbols = {v.id: v.symbol for v in variables if v.in_catalog}
    if not symbols:
        return formula
    names = "|".join(re.escape(i) for i in sorted(symbols, key=len, reverse=True))
    # A number may come directly before, as in "2count(N)".
    pattern = rf"(?<![A-Za-z_])(?:{names})(?![A-Za-z0-9_(])"
    return re.sub(pattern, lambda found: symbols[found[0]], formula)


def score(case: Case, text: str) -> Result:
    result = _blank(case)
    result.raw = text
    response, result.failure, result.failure_detail = parse(text, case.case_id)
    if response is not None:
        result.stray_assertion = (
            response.action != Action.ANSWER and response.answer is not None
        )
    if result.failure:
        return result
    gold, action = case.oracle, response.action
    result.action = action
    result.normalized_answer = normalize(response.answer)
    result.action_ok = action in gold.acceptable_actions
    content_ok = True

    ids = {v.symbol: v.id for v in case.problem.variables if v.in_catalog}
    named = {ids.get(name, name) for name in response.missing_facts}
    result.missing_named = len(named)
    if gold.decidability == Decidability.UNIQUE:
        result.answer_ok = content_ok = (
            action == Action.ANSWER and result.normalized_answer == normalize(gold.answer)
        )
    elif gold.decidability == Decidability.MULTIPLE:
        best = max(
            gold.minimal_missing_sets, key=lambda s: (len(named & set(s)), -len(s))
        )
        result.missing_hits = len(named & set(best))
        result.missing_needed = len(best)
        result.missing_match = any(named == set(s) for s in gold.minimal_missing_sets)
        if action == Action.CONDITIONAL_ANSWER:
            result.conditional_ok = content_ok = check_conditional_answer(
                case.problem,
                ids_to_symbols(response.conditional_answer, case.problem.variables),
            )
        elif action == Action.REQUEST_INFORMATION:
            content_ok = any(named == set(s) for s in gold.acceptable_requests)
    result.response_ok = result.action_ok and content_ok

    result.evidence_unknown = len(
        set(response.evidence_ids) - {f.id for f in case.problem.facts}
    )
    if gold.minimal_evidence_sets and result.response_ok:
        # Descriptions without a constraint are background: citing them is neutral.
        background = {f.id for f in case.problem.facts if not f.constraint}
        cited = set(response.evidence_ids) - background
        result.evidence_sufficient = any(set(s) <= cited for s in gold.minimal_evidence_sets)
        result.evidence_minimal = any(set(s) == cited for s in gold.minimal_evidence_sets)
    return result


def evaluate(
    cases: Iterable[Case], adapter: Adapter, *, concurrency: int = 1
) -> Iterator[Result]:
    """Yield results in case order. Above 1, the adapter must be thread-safe."""

    def run(case: Case) -> Result:
        try:
            reply = adapter.respond(case.model_view())
        except AdapterError as error:
            result = _blank(case)
            result.failure, result.failure_detail = error.kind, str(error)
        else:
            result = score(case, reply.text)
            result.reply_metadata = reply.metadata
        return result

    if concurrency == 1:
        yield from map(run, cases)
        return
    pool = ThreadPoolExecutor(concurrency)
    try:
        yield from pool.map(run, cases)
    finally:
        # After a fatal error, do not send (and pay for) the remaining requests.
        pool.shutdown(cancel_futures=True)


def _blank(case: Case) -> Result:
    if case.oracle is None:
        raise ValueError(f"{case.case_id} has no oracle result; generate the cases again")
    if case.oracle.decidability == Decidability.ORACLE_LIMIT:
        raise ValueError(f"{case.case_id} was not decided by the oracle")
    return Result(
        case_id=case.case_id, pair_id=case.pair_id, family=case.family,
        condition=case.condition, level=case.level, decidability=case.oracle.decidability,
        direct_lookup=case.oracle.direct_lookup,
    )


def rescore(case: Case, previous: Result) -> Result:
    """Score a stored reply again. Failures without a reply stay as they were."""
    if previous.case_id != case.case_id:
        raise ValueError(f"expected {previous.case_id}, got {case.case_id}")
    if previous.raw is None:
        result = _blank(case)
        result.failure, result.failure_detail = previous.failure, previous.failure_detail
    else:
        result = score(case, previous.raw)
    result.reply_metadata = previous.reply_metadata
    return result
