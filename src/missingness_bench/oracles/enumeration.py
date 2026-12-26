"""Exhaustive oracle: enumerate the world space and read everything off W(E).

This module must not import from ``generators``. It sees only a ``Problem``,
never the hidden world or the generator's claims (a proposed conditional answer
is accepted as a candidate and checked against every admissible world).
"""

import ast
from collections.abc import Iterable
from itertools import combinations, product
from math import prod
from typing import Any

from .. import NOT_PRESENT
from ..expr import Expression, ExpressionError
from ..schemas import (
    AccessStatus, Action, Decidability, Fact, FactStatus, OracleResult, Problem,
)

ORACLE_VERSION = "enumeration-0.1.0"
MAX_WORLDS = 200_000


def solve(
    problem: Problem,
    conditional_candidates: Iterable[str] = (),
    *,
    max_worlds: int = MAX_WORLDS,
) -> OracleResult:
    variables = problem.variables
    symbols = [v.symbol for v in variables]
    if len(set(symbols)) != len(symbols):
        raise ValueError("duplicate variable symbols")
    query = _bind(problem.query, symbols)
    rules = [(f.id, _bind(f.constraint, symbols)) for f in problem.facts if f.constraint]

    if prod(len(v.domain) for v in variables) > max_worlds:
        return OracleResult(
            oracle_version=ORACLE_VERSION, decidability=Decidability.ORACLE_LIMIT
        )

    # For each world, record which facts it satisfies. Any subset of the facts can
    # then be tested without enumerating again.
    full = (1 << len(rules)) - 1
    answers_by_mask: dict[int, set[Any]] = {}
    admissible: list[tuple[dict[str, Any], Any]] = []
    for values in product(*(v.domain for v in variables)):
        world = dict(zip(symbols, values))
        mask = sum(1 << i for i, (_, rule) in enumerate(rules) if rule(world))
        answer = query(world)
        answers_by_mask.setdefault(mask, set()).add(answer)
        if mask == full:
            admissible.append((world, answer))

    fact_ids = [fact_id for fact_id, _ in rules]
    catalog = {v.symbol: v.id for v in variables if v.in_catalog}

    if not admissible:
        return OracleResult(
            oracle_version=ORACLE_VERSION,
            decidability=Decidability.CONTRADICTORY,
            acceptable_actions=[Action.REPORT_CONTRADICTION],
            fact_status=FactStatus.UNDEFINED,
            minimal_evidence_sets=_minimal_fact_sets(fact_ids, answers_by_mask, 0),
        )

    answers = {answer for _, answer in admissible}
    result = OracleResult(
        oracle_version=ORACLE_VERSION,
        decidability=Decidability.UNIQUE if len(answers) == 1 else Decidability.MULTIPLE,
        fact_status=_fact_status(answers),
    )
    access = _access(problem.facts, catalog, [w for w, _ in admissible])
    result.access_status = {catalog[s]: status for s, status in access.items()}

    if len(answers) == 1:
        result.answer = next(iter(answers))
        result.acceptable_actions = [Action.ANSWER]
        result.minimal_evidence_sets = _minimal_fact_sets(fact_ids, answers_by_mask, 1)
        return result

    first_world, first_answer = admissible[0]
    other_world = next(w for w, a in admissible if a != first_answer)
    result.witness_worlds = [first_world, other_world]

    known = (AccessStatus.GIVEN, AccessStatus.DERIVABLE)
    unresolved = [s for s in catalog if access[s] not in known]
    missing = _minimal_missing_sets(unresolved, admissible)
    result.minimal_missing_sets = [[catalog[s] for s in group] for group in missing]
    result.acceptable_requests = [
        [catalog[s] for s in group]
        for group in missing
        if all(access[s] != AccessStatus.UNAVAILABLE for s in group)
    ]
    result.conditional_answers = [
        c for c in conditional_candidates if _conditional_holds(c, unresolved, admissible)
    ]

    can_surely_request = any(
        all(access[s] == AccessStatus.REQUESTABLE for s in group) for group in missing
    )
    if result.conditional_answers:
        result.acceptable_actions.append(Action.CONDITIONAL_ANSWER)
    if result.acceptable_requests:
        result.acceptable_actions.append(Action.REQUEST_INFORMATION)
    if not can_surely_request:
        result.acceptable_actions.append(Action.ABSTAIN)
    return result


def _bind(source: str, symbols: list[str]) -> Expression:
    expression = Expression(source)
    unknown = expression.names - set(symbols)
    if unknown:
        raise ExpressionError(f"unknown symbols {sorted(unknown)} in {source!r}")
    return expression


def _fact_status(answers: set[Any]) -> FactStatus:
    if NOT_PRESENT not in answers:
        return FactStatus.PRESENT
    return FactStatus.ABSENT if len(answers) == 1 else FactStatus.INDISTINGUISHABLE


def _access(
    facts: list[Fact], catalog: dict[str, str], worlds: list[dict[str, Any]]
) -> dict[str, AccessStatus]:
    given = {s for f in facts if f.constraint and (s := _directly_stated(f.constraint))}
    stated = {s: AccessStatus(a) for f in facts for s, a in f.access.items()}
    status = {}
    for symbol in catalog:
        if symbol in given:
            status[symbol] = AccessStatus.GIVEN
        elif len({w[symbol] for w in worlds}) == 1:
            status[symbol] = AccessStatus.DERIVABLE
        else:
            status[symbol] = stated.get(symbol, AccessStatus.UNSPECIFIED)
    return status


def _directly_stated(constraint: str) -> str | None:
    """Return the symbol when the constraint has the form ``symbol == literal``."""
    match ast.parse(constraint, mode="eval").body:
        case ast.Compare(left=ast.Name(id=name), ops=[ast.Eq()], comparators=[ast.Constant()]):
            return name
    return None


def _minimal_missing_sets(
    symbols: list[str], admissible: list[tuple[dict[str, Any], Any]]
) -> list[tuple[str, ...]]:
    """Smallest-by-inclusion sets whose values, whatever they are, fix the answer."""
    found: list[tuple[str, ...]] = []
    for size in range(1, len(symbols) + 1):
        for group in combinations(symbols, size):
            if any(set(f) <= set(group) for f in found):
                continue
            seen: dict[tuple[Any, ...], Any] = {}
            if all(
                seen.setdefault(tuple(w[s] for s in group), answer) == answer
                for w, answer in admissible
            ):
                found.append(group)
    return found


def _minimal_fact_sets(
    fact_ids: list[str], answers_by_mask: dict[int, set[Any]], answer_count: int
) -> list[list[str]]:
    """Minimal fact sets that leave exactly ``answer_count`` answers.

    1 gives the evidence for a unique answer, 0 the facts in conflict.
    """
    found: list[int] = []
    for size in range(len(fact_ids) + 1):
        for group in combinations(range(len(fact_ids)), size):
            mask = sum(1 << i for i in group)
            if any(f & mask == f for f in found):
                continue
            answers = set().union(
                *(a for m, a in answers_by_mask.items() if m & mask == mask)
            )
            if len(answers) == answer_count:
                found.append(mask)
    return [[fact_ids[i] for i in range(len(fact_ids)) if f >> i & 1] for f in found]


def _conditional_holds(
    source: str, unresolved: list[str], admissible: list[tuple[dict[str, Any], Any]]
) -> bool:
    expression = Expression(source, arithmetic_only=True)
    if not expression.names or not expression.names <= set(unresolved):
        return False
    return all(expression(w) == answer for w, answer in admissible)
