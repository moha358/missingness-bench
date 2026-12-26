"""Exhaustive oracle: enumerate the world space and read everything off W(E).

This module must not import from ``generators``. It sees only a ``Problem``,
never the hidden world or the generator's claims. Verdicts depend on the
problem alone; submitted formulas are judged by ``check_conditional_answer``.
"""

import ast
from fractions import Fraction
from itertools import combinations, product
from math import prod
from typing import Any

from .. import NOT_PRESENT
from ..expr import Expression, ExpressionError
from ..schemas import (
    AccessStatus, Action, Decidability, Fact, FactStatus, OracleResult, Problem,
)

ORACLE_VERSION = "enumeration-0.2.0"
MAX_WORLDS = 200_000


def solve(problem: Problem, *, max_worlds: int = MAX_WORLDS) -> OracleResult:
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

    direct_lookup = problem.query.strip() in catalog

    if not admissible:
        return OracleResult(
            oracle_version=ORACLE_VERSION,
            decidability=Decidability.CONTRADICTORY,
            acceptable_actions=[Action.REPORT_CONTRADICTION],
            fact_status=FactStatus.UNDEFINED,
            minimal_evidence_sets=_minimal_fact_sets(fact_ids, answers_by_mask, 0),
            direct_lookup=direct_lookup,
        )

    answers = {answer for _, answer in admissible}
    result = OracleResult(
        oracle_version=ORACLE_VERSION,
        decidability=Decidability.UNIQUE if len(answers) == 1 else Decidability.MULTIPLE,
        fact_status=_fact_status(answers),
        direct_lookup=direct_lookup,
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

    unresolved = _unresolved(access)
    missing = _minimal_missing_sets(unresolved, admissible)
    result.minimal_missing_sets = [[catalog[s] for s in group] for group in missing]
    result.acceptable_requests = [
        [catalog[s] for s in group]
        for group in missing
        if all(access[s] != AccessStatus.UNAVAILABLE for s in group)
    ]
    formulas = (
        _formula(group, admissible)
        for group in missing
        if problem.query.strip() not in group
    )
    result.conditional_answers = [f for f in formulas if f]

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


def _formula(
    symbols: tuple[str, ...], admissible: list[tuple[dict[str, Any], Any]]
) -> str | None:
    """Express the answer through ``symbols``, or return None if that is not possible.

    The formula is a sum of products of distinct symbols with integer coefficients,
    found by solving a linear system over all admissible worlds.
    """
    if any(type(answer) is not int for _, answer in admissible):
        return None
    points = {tuple(w[s] for s in symbols): answer for w, answer in admissible}
    if any(type(x) is not int for point in points for x in point):
        return None
    terms = [
        group for size in range(len(symbols) + 1)
        for group in combinations(range(len(symbols)), size)
    ]
    rows = [
        [Fraction(prod(point[i] for i in term)) for term in terms] + [Fraction(answer)]
        for point, answer in points.items()
    ]
    pivots: list[int] = []
    for column in range(len(terms)):
        rank = len(pivots)
        pivot = next((r for r in range(rank, len(rows)) if rows[r][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        rows[rank] = [x / rows[rank][column] for x in rows[rank]]
        for r, row in enumerate(rows):
            if r != rank and (factor := row[column]):
                rows[r] = [x - factor * y for x, y in zip(row, rows[rank])]
        pivots.append(column)
    if any(row[-1] for row in rows[len(pivots):]):
        return None
    parts = []
    for row, column in zip(rows, pivots):
        value = row[-1]
        if value.denominator != 1:
            return None
        if value:
            names = [symbols[i] for i in terms[column]]
            factors = names if names and value == 1 else [str(value), *names]
            parts.append(" * ".join(factors))
    return " + ".join(parts)


def check_conditional_answer(problem: Problem, source: str) -> bool:
    """Judge a submitted formula: does it give the answer in every admissible world?

    It may use only unresolved catalog facts. When the question asks for a catalog
    fact itself, repeating that fact is a restatement and is rejected, while a
    formula in other facts is accepted. Unusable text returns False.
    """
    try:
        expression = Expression(source, arithmetic_only=True)
    except ExpressionError:
        return False
    symbols = [v.symbol for v in problem.variables]
    query = _bind(problem.query, symbols)
    rules = [_bind(f.constraint, symbols) for f in problem.facts if f.constraint]
    every_world = (
        dict(zip(symbols, values))
        for values in product(*(v.domain for v in problem.variables))
    )
    worlds = [w for w in every_world if all(rule(w) for rule in rules)]
    catalog = {v.symbol: v.id for v in problem.variables if v.in_catalog}
    allowed = set(_unresolved(_access(problem.facts, catalog, worlds)))
    allowed.discard(problem.query.strip())
    if not worlds or not expression.names or not expression.names <= allowed:
        return False
    if len({query(w) for w in worlds}) == 1:
        return False
    try:
        return all(expression(w) == query(w) for w in worlds)
    except TypeError:  # a symbol may hold text, such as "not_present"
        return False


def _unresolved(access: dict[str, AccessStatus]) -> list[str]:
    known = (AccessStatus.GIVEN, AccessStatus.DERIVABLE)
    return [s for s, status in access.items() if status not in known]
