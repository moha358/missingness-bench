"""Exhaustive oracle: find every world in W(E) and read everything off it.

The search drops a partial world as soon as a fact rules it out, and never samples.
Beyond its limits it answers ``oracle_limit`` instead of guessing.

This module must not import from ``generators``. It sees only a ``Problem``,
never the hidden world or the generator's claims. Verdicts depend on the
problem alone; submitted formulas are judged by ``check_conditional_answer``.
"""

import ast
import re
from fractions import Fraction
from itertools import combinations
from math import prod
from typing import Any

from .. import NOT_PRESENT
from ..expr import Expression, ExpressionError
from ..schemas import (
    AccessStatus, Action, Decidability, Fact, FactStatus, OracleResult, Problem, Variable,
)

ORACLE_VERSION = "enumeration-0.4.0"
MAX_WORLDS = 200_000
"""Partial worlds visited while looking for W(E)."""
MAX_STATES = 1_000_000
"""Partial results kept while looking for minimal sets of facts."""

_JUXTAPOSED = re.compile(r"(?<![A-Za-z0-9_])([0-9]+)(?=[A-Za-z_])")


class _LimitReached(Exception):
    pass


def solve(problem: Problem, *, max_worlds: int = MAX_WORLDS) -> OracleResult:
    variables = problem.variables
    symbols = [v.symbol for v in variables]
    if len(set(symbols)) != len(symbols):
        raise ValueError("duplicate variable symbols")
    query = _bind(problem.query, symbols)
    rules = [(f.id, _bind(f.constraint, symbols)) for f in problem.facts if f.constraint]

    try:
        return _solve(problem, query, rules, max_worlds)
    except _LimitReached:
        return OracleResult(
            oracle_version=ORACLE_VERSION, decidability=Decidability.ORACLE_LIMIT
        )


def _solve(
    problem: Problem, query: Expression, rules: list[tuple[str, Expression]], max_worlds: int
) -> OracleResult:
    variables = problem.variables
    constraints = [rule for _, rule in rules]
    admissible = [
        (world, query(world)) for world in _worlds(variables, constraints, max_worlds)
    ]
    fact_ids = [fact_id for fact_id, _ in rules]
    catalog = {v.symbol: v.id for v in variables if v.in_catalog}

    direct_lookup = problem.query.strip() in catalog

    if not admissible:
        return OracleResult(
            oracle_version=ORACLE_VERSION,
            decidability=Decidability.CONTRADICTORY,
            acceptable_actions=[Action.REPORT_CONTRADICTION],
            fact_status=FactStatus.UNDEFINED,
            minimal_evidence_sets=_evidence(variables, fact_ids, constraints, None),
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
        result.minimal_evidence_sets = _evidence(variables, fact_ids, constraints, query)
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


def _worlds(
    variables: list[Variable], rules: list[Expression], limit: int
) -> list[dict[str, Any]]:
    """Every world that satisfies all rules, in the order of the variables' domains."""
    if not all(rule({}) for rule in rules if not rule.names):
        return []
    domains = {
        v.symbol: [
            x for x in v.domain
            if all(rule({v.symbol: x}) for rule in rules if rule.names == {v.symbol})
        ]
        for v in variables
    }
    wide = [rule for rule in rules if len(rule.names) > 1]
    order: list[str] = []
    checks: list[list[Expression]] = []
    while len(order) < len(variables):
        known = set(order)

        def urgency(symbol: str) -> tuple[int, int, int]:
            touching = [r for r in wide if symbol in r.names]
            closed = sum(r.names <= known | {symbol} for r in touching)
            linked = sum(bool(r.names & known) for r in touching)
            return -closed, -linked, len(domains[symbol])

        order.append(min((s for s in domains if s not in known), key=urgency))
        now = {*order}
        checks.append([r for r in wide if order[-1] in r.names and r.names <= now])

    partial: list[dict[str, Any]] = [{}]
    visited = 0
    for symbol, closing in zip(order, checks):
        extended = []
        for world in partial:
            for value in domains[symbol]:
                visited += 1
                if visited > limit:
                    raise _LimitReached
                candidate = {**world, symbol: value}
                if all(rule(candidate) for rule in closing):
                    extended.append(candidate)
        partial = extended
    rank = {v.symbol: {x: i for i, x in enumerate(v.domain)} for v in variables}
    partial.sort(key=lambda w: [rank[s][w[s]] for s in rank])
    return [{s: w[s] for s in rank} for w in partial]


def _evidence(
    variables: list[Variable], fact_ids: list[str], rules: list[Expression],
    query: Expression | None,
) -> list[list[str]]:
    """Minimal sets of facts that settle ``query``, or that conflict if it is None.

    Facts that share no variable, even indirectly, do not restrict each other. A
    conflict therefore lies within one connected part, and only the parts that the
    query touches can settle it.
    """
    parts = _connected(rules)
    if query is not None:
        parts = [[i for part in parts if part[1] & query.names for i in part[0]]]
    else:
        parts = [part[0] for part in parts]
    found = []
    for part in parts:
        indices = sorted(part)
        answers = _answers_by_mask(variables, [rules[i] for i in indices], query)
        found += [
            [indices[i] for i in group]
            for group in _minimal_fact_sets(len(indices), answers, 0 if query is None else 1)
        ]
    return [[fact_ids[i] for i in group] for group in sorted(found, key=lambda g: (len(g), g))]


def _connected(rules: list[Expression]) -> list[tuple[list[int], set[str]]]:
    """Group rule indices by shared variables."""
    parts: list[tuple[list[int], set[str]]] = []
    for index, rule in enumerate(rules):
        joined, names = [index], set(rule.names)
        apart = []
        for part in parts:
            if part[1] & names:
                joined += part[0]
                names |= part[1]
            else:
                apart.append(part)
        parts = [*apart, (joined, names)]
    return parts


def _answers_by_mask(
    variables: list[Variable], rules: list[Expression], query: Expression | None
) -> dict[int, set[Any]]:
    """For each set of rules that some world satisfies exactly, the possible answers.

    Variables are added one at a time and forgotten once no rule or query needs
    them, so that worlds which cannot differ any more are counted once.
    """
    asked = query.names if query else frozenset()
    needed = asked.union(*(rule.names for rule in rules))
    domains = {v.symbol: v.domain for v in variables if v.symbol in needed}
    pending = dict(enumerate(rules))
    live: list[str] = []
    states: set[tuple[tuple[Any, ...], int]] = {
        ((), sum(1 << i for i, r in pending.items() if not r.names and r({})))
    }
    remaining = list(domains)

    def kept_after(symbol: str) -> list[str]:
        now = {*live, symbol}
        left = [r for r in pending.values() if not r.names <= now]
        # A name that a later rule or the query uses has to stay.
        return [s for s in (*live, symbol) if s in asked or any(s in r.names for r in left)]

    while remaining:
        symbol = min(remaining, key=lambda s: prod(len(domains[x]) for x in kept_after(s)))
        remaining.remove(symbol)
        keep = kept_after(symbol)
        names = [*live, symbol]
        positions = [names.index(s) for s in keep]
        closing = {i: r for i, r in pending.items() if r.names and r.names <= set(names)}
        reached = set()
        for values, mask in states:
            for value in domains[symbol]:
                full = (*values, value)
                world = dict(zip(names, full))
                now = mask
                for i, rule in closing.items():
                    if rule(world):
                        now |= 1 << i
                reached.add((tuple(full[p] for p in positions), now))
            if len(reached) > MAX_STATES:
                raise _LimitReached
        pending = {i: r for i, r in pending.items() if i not in closing}
        live, states = keep, reached

    answers: dict[int, set[Any]] = {}
    for values, mask in states:
        answer = query(dict(zip(live, values))) if query else None
        answers.setdefault(mask, set()).add(answer)
    return answers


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
    count: int, answers_by_mask: dict[int, set[Any]], answer_count: int
) -> list[list[int]]:
    """Minimal fact sets that leave exactly ``answer_count`` answers.

    1 gives the evidence for a unique answer, 0 the facts in conflict.
    """
    found: list[int] = []
    for size in range(count + 1):
        for group in combinations(range(count), size):
            mask = sum(1 << i for i in group)
            if any(f & mask == f for f in found):
                continue
            answers = set().union(
                *(a for m, a in answers_by_mask.items() if m & mask == mask)
            )
            if len(answers) == answer_count:
                found.append(mask)
    return [[i for i in range(count) if f >> i & 1] for f in found]


def _formula(
    symbols: tuple[str, ...], admissible: list[tuple[dict[str, Any], Any]]
) -> str | None:
    """Express the answer through ``symbols``, or return None if that is not possible.

    If the answer always equals one unknown fact, its symbol is the formula, for
    text as well as numbers. Otherwise the formula is a sum of products of distinct
    symbols with integer coefficients, found by solving a linear system over all
    admissible worlds.
    """
    if len(symbols) == 1 and all(w[symbols[0]] == answer for w, answer in admissible):
        return symbols[0]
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
    formula in other facts is accepted. A number directly before a symbol multiplies
    it, as in ``5P``. Unusable text returns False.
    """
    try:
        expression = Expression(_JUXTAPOSED.sub(r"\1*", source), arithmetic_only=True)
    except ExpressionError:
        return False
    symbols = [v.symbol for v in problem.variables]
    query = _bind(problem.query, symbols)
    rules = [_bind(f.constraint, symbols) for f in problem.facts if f.constraint]
    worlds = _worlds(problem.variables, rules, MAX_WORLDS)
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
