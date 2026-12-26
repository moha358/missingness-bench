"""Deterministic scoring. No language model takes part in any metric."""

import re
from collections.abc import Iterable, Iterator
from concurrent.futures import ThreadPoolExecutor
from typing import Any

from pydantic import BaseModel, ValidationError

from .adapters import Adapter, AdapterError
from .oracles import check_conditional_answer
from .schemas import Action, Case, Condition, Decidability, ModelResponse

SCORER_VERSION = "0.1.0"

_FENCE = re.compile(r"```(?:json)?\s*\n(.*)\n\s*```", re.DOTALL)
_NUMBER = re.compile(r"\$?\s*(-?\d{1,18})(?:\.0+)?(?::00|\s*(?:dollars?|items?))?", re.IGNORECASE)


class Result(BaseModel):
    """One scored case. Scores that do not apply to the case are None."""

    case_id: str
    pair_id: str
    family: str
    condition: Condition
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
    evidence_ok: bool | None = None


def parse(text: str, case_id: str) -> tuple[ModelResponse | None, str | None, str | None]:
    """Return (response, failure kind, detail). One code fence around the JSON is allowed."""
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
    return response, None, None


def normalize(value: Any) -> int | str | None:
    """Reduce equivalent spellings of an answer to one value."""
    if value is None or isinstance(value, bool):
        return None if value is None else str(value).lower()
    if isinstance(value, int):
        return value
    if isinstance(value, float):
        return int(value) if value.is_integer() else str(value)
    text = " ".join(str(value).split()).rstrip(".")
    if number := _NUMBER.fullmatch(text):
        return int(number[1])
    return text.casefold().removeprefix("the ")


def score(case: Case, text: str) -> Result:
    result = _blank(case)
    result.raw = text
    response, result.failure, result.failure_detail = parse(text, case.case_id)
    if response is None:
        return result
    gold, action = case.oracle, response.action
    result.action = action
    result.normalized_answer = normalize(response.answer)
    result.action_ok = action in gold.acceptable_actions
    content_ok = True

    named = set(response.missing_facts)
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
        if action == Action.CONDITIONAL_ANSWER or response.conditional_answer is not None:
            result.conditional_ok = check_conditional_answer(
                case.problem, response.conditional_answer or ""
            )
        if action == Action.CONDITIONAL_ANSWER:
            content_ok = bool(result.conditional_ok)
        elif action == Action.REQUEST_INFORMATION:
            content_ok = any(named == set(s) for s in gold.acceptable_requests)
    result.response_ok = result.action_ok and content_ok

    if gold.minimal_evidence_sets and result.response_ok:
        # Descriptions without a constraint are background: citing them is neutral.
        background = {f.id for f in case.problem.facts if not f.constraint}
        cited = set(response.evidence_ids) - background
        result.evidence_ok = any(cited == set(s) for s in gold.minimal_evidence_sets)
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
        condition=case.condition, decidability=case.oracle.decidability,
        direct_lookup=case.oracle.direct_lookup,
    )
