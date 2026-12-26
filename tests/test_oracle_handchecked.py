"""Small problems whose answers were worked out by hand, without the generators.

Sources: the box table in absence-bench-v0.1.md section 4.3 and the shipping
example in docs/research/research-vision.md, plus cases for the other axes.
"""

import random
from itertools import combinations, product

import pytest

from missingness_bench import NOT_PRESENT
from missingness_bench.expr import Expression, ExpressionError
from missingness_bench.oracles import check_conditional_answer, solve
from missingness_bench.schemas import Fact, Problem, Variable


def problem(domains, constraints, query, *, hidden=(), access=None):
    return Problem(
        variables=[
            Variable(symbol=s, id=f"v({s})", description=s, domain=list(d), in_catalog=s not in hidden)
            for s, d in domains.items()
        ],
        facts=[
            Fact(id=f"f{i}", text="-", constraint=c, access=(access or {}) if i == 1 else {})
            for i, c in enumerate(constraints, 1)
        ],
        query_text="-",
        query=query,
    )


BOXES = {"A": range(21), "B": range(21), "C": range(21)}
BOX_FACTS = ["A == 3", "B == 2 * A"]


@pytest.mark.parametrize(
    "extra, query, answer, evidence",
    [
        ([], "B", 6, [["f1", "f2"]]),
        ([], "A + B", 9, [["f1", "f2"]]),
        # Total 12: C = 12 - 3 - 6 = 3.
        (["A + B + C == 12"], "C", 3, [["f1", "f2", "f3"]]),
    ],
)
def test_box_table_decidable(extra, query, answer, evidence):
    result = solve(problem(BOXES, BOX_FACTS + extra, query))
    assert (result.decidability, result.answer) == ("unique", answer)
    assert result.acceptable_actions == ["answer"]
    assert result.minimal_evidence_sets == evidence
    assert result.witness_worlds == []


def test_box_table_total_is_undecidable():
    result = solve(problem(BOXES, BOX_FACTS, "A + B + C"))
    assert result.decidability == "multiple"
    assert result.answer is None
    assert result.minimal_missing_sets == [["v(C)"]]
    assert result.conditional_answers == ["9 + C"]
    assert result.direct_lookup is False
    first, second = result.witness_worlds
    assert (first["A"], first["B"]) == (second["A"], second["B"]) == (3, 6)
    assert first["C"] != second["C"]


def test_not_shown_does_not_mean_zero():
    result = solve(problem(BOXES, BOX_FACTS, "C == 0"))
    assert result.decidability == "multiple"
    assert result.minimal_missing_sets == [["v(C)"]]
    assert result.acceptable_actions == ["request_information", "abstain"]


def test_same_observation_different_questions():
    # Shipped on day 1; arrival day unknown but not before shipping.
    domains = {"ship": range(-5, 11), "arrive": range(-5, 11)}
    facts = ["ship == 1", "arrive >= ship"]
    shipped = solve(problem(domains, facts, "ship <= 2"))
    arrived_by_3 = solve(problem(domains, facts, "arrive <= 3"))
    arrived_by_0 = solve(problem(domains, facts, "arrive <= 0"))
    assert (shipped.decidability, shipped.answer) == ("unique", True)
    assert arrived_by_3.decidability == "multiple"
    assert arrived_by_3.minimal_missing_sets == [["v(arrive)"]]
    # The arrival day stays unknown, yet this question is decidable.
    assert (arrived_by_0.decidability, arrived_by_0.answer) == ("unique", False)


def test_alternative_and_joint_missing_sets():
    domains = {"X": range(5), "Y": range(5), "Z": range(5)}
    # X and Y determine each other, so either one is enough.
    either = solve(problem(domains, ["X + Y == 4"], "X"))
    assert either.minimal_missing_sets == [["v(X)"], ["v(Y)"]]
    both = solve(problem(domains, ["Z == 1"], "X + Y"))
    assert both.minimal_missing_sets == [["v(X)", "v(Y)"]]


def test_contradiction_reports_the_facts_in_conflict():
    result = solve(problem(BOXES, ["A == 3", "C == 1", "A == 4"], "A + B"))
    assert result.decidability == "contradictory"
    assert result.fact_status == "undefined"
    assert result.acceptable_actions == ["report_contradiction"]
    assert result.minimal_evidence_sets == [["f1", "f3"]]


def test_absence_needs_a_closed_world():
    domains = {"X": [1, 2, NOT_PRESENT], "Y": [1, 2, NOT_PRESENT]}
    closed = solve(problem(domains, ["Y == 1", f'X == "{NOT_PRESENT}"'], "X"))
    excerpt = solve(problem(domains, ["Y == 1"], "X"))
    assert (closed.answer, closed.fact_status) == (NOT_PRESENT, "absent")
    assert (excerpt.answer, excerpt.fact_status) == (None, "indistinguishable")


@pytest.mark.parametrize(
    "access, actions, requests",
    [
        ({}, {"conditional_answer", "request_information", "abstain"}, [["v(C)"]]),
        ({"C": "requestable"}, {"conditional_answer", "request_information"}, [["v(C)"]]),
        ({"C": "unavailable"}, {"conditional_answer", "abstain"}, []),
    ],
)
def test_access_changes_the_acceptable_actions(access, actions, requests):
    result = solve(problem(BOXES, BOX_FACTS, "A + B + C", access=access))
    assert set(result.acceptable_actions) == actions
    assert result.acceptable_requests == requests
    assert result.minimal_missing_sets == [["v(C)"]]


TOTAL = problem(BOXES, BOX_FACTS, "A + B + C")


@pytest.mark.parametrize("formula", ["9 + C", "C + 3 * 3", "C - -9", "2 * C + 9 - C", "2C + 9 - C", "9+1C"])
def test_equivalent_formulas_are_accepted(formula):
    assert check_conditional_answer(TOTAL, formula)


@pytest.mark.parametrize(
    "formula",
    [
        "10 + C",  # wrong
        "A + B + C",  # restates the question although A and B are known
        "3C + 9", "9 + 1e1", "9 + 1(C)", "9 + C1",
        "9", "9 + C - D", "9 + C ** 1", "not a formula", "",
    ],
)
def test_wrong_or_empty_formulas_are_rejected(formula):
    assert not check_conditional_answer(TOTAL, formula)


def test_restating_a_lookup_is_not_a_conditional_answer():
    domains = {"X": range(5), "Y": range(5)}
    lookup = problem(domains, ["Y == 1"], "X")
    result = solve(lookup)
    assert result.direct_lookup
    assert result.conditional_answers == []
    assert result.acceptable_actions == ["request_information", "abstain"]
    assert not check_conditional_answer(lookup, "X")
    # A formula in another unknown does add information: X = 4 - Y.
    related = problem(domains, ["X + Y == 4"], "X")
    assert solve(related).conditional_answers == ["4 + -1 * Y"]
    assert check_conditional_answer(related, "4 - Y")
    assert not check_conditional_answer(related, "X")


def test_a_bare_unknown_can_be_a_useful_result():
    # With A = B = 0, the total is simply C. That is a computed result.
    total = problem(BOXES, ["A == 0", "B == 0"], "A + B + C")
    assert solve(total).conditional_answers == ["C"]
    assert check_conditional_answer(total, "C")


def test_formulas_with_products_and_without_integer_form():
    domains = {"P": range(4), "Q": range(4), "S": range(4)}
    joint = solve(problem(domains, ["S == 2"], "P * Q + S"))
    assert joint.minimal_missing_sets == [["v(P)", "v(Q)"]]
    assert joint.conditional_answers == ["2 + P * Q"]
    # B = 2A: A + B is 3A, but it has no integer formula in B alone.
    halves = solve(problem(BOXES, ["B == 2 * A"], "A + B"))
    assert halves.minimal_missing_sets == [["v(A)"], ["v(B)"]]
    assert halves.conditional_answers == ["3 * A"]


def test_zero_price_makes_the_unknown_quantity_irrelevant():
    domains = {"P": range(4), "Q": range(4), "S": range(4)}
    result = solve(problem(domains, ["P == 0", "S == 2"], "P * Q + S"))
    assert (result.decidability, result.answer) == ("unique", 2)
    assert result.access_status["v(Q)"] == "unspecified"


def test_text_values_have_no_formula():
    lookup = problem({"X": [1, 2, NOT_PRESENT], "Y": [1, 2]}, [], "X")
    assert not check_conditional_answer(lookup, "Y")
    assert solve(lookup).conditional_answers == []


def test_text_can_be_answered_through_another_unknown():
    rooms = ["East Room", "West Room"]
    domains = {"owner_room": rooms, "location": rooms}
    kept = problem(domains, ["location == owner_room"], "location", hidden=["location"])
    result = solve(kept)
    assert result.conditional_answers == ["owner_room"]
    assert "conditional_answer" in result.acceptable_actions
    assert check_conditional_answer(kept, "owner_room")
    # Asked for the owner's room itself, the same symbol only repeats the question.
    lookup = problem(domains, ["location == owner_room"], "owner_room", hidden=["location"])
    assert solve(lookup).conditional_answers == []
    assert not check_conditional_answer(lookup, "owner_room")


def test_access_status_axis():
    result = solve(problem(BOXES, BOX_FACTS, "C", access={"C": "requestable"}))
    assert result.access_status == {
        "v(A)": "given", "v(B)": "derivable", "v(C)": "requestable",
    }


def test_hidden_variables_cannot_be_requested():
    domains = {"C": range(4), "T": range(4)}
    result = solve(problem(domains, ["T == C"], "T", hidden=["T"]))
    assert result.minimal_missing_sets == [["v(C)"]]


def test_oracle_admits_its_limit():
    result = solve(problem(BOXES, [], "A"), max_worlds=100)
    assert result.decidability == "oracle_limit"
    assert result.acceptable_actions == []


def test_unknown_symbol_is_an_error_not_a_verdict():
    with pytest.raises(ExpressionError):
        solve(problem(BOXES, ["Q == 1"], "A"))


def brute_force(p):
    """W(E) and the minimal evidence straight from the definitions, without any pruning."""
    names = [v.symbol for v in p.variables]
    every = [dict(zip(names, x)) for x in product(*(v.domain for v in p.variables))]
    rules = [Expression(f.constraint) for f in p.facts]
    query = Expression(p.query)

    def answers(group):
        return {query(w) for w in every if all(rules[i](w) for i in group)}

    everything = answers(range(len(rules)))
    target = min(len(everything), 2)
    minimal = []
    if target < 2:
        for size in range(len(rules) + 1):
            for group in combinations(range(len(rules)), size):
                if not any(set(m) <= set(group) for m in minimal) and len(answers(group)) == target:
                    minimal.append(group)
    verdict = ["contradictory", "unique", "multiple"][target]
    return verdict, [[f"f{i + 1}" for i in group] for group in minimal]


def test_search_agrees_with_brute_force():
    rng = random.Random(0)
    templates = [
        "{x} == {n}", "{x} == {y}", "{x} + {y} == {n}", "{x} != {y}", "{x} * {y} == {n}",
        "({x} != {n} or {y} == {n})", "{x} > {n}",
    ]
    seen = set()
    for _ in range(600):
        names = "abcde"[: rng.randint(2, 5)]
        constraints = []
        for _ in range(rng.randint(1, 5)):
            x, y = rng.sample(names, 2)
            constraints.append(rng.choice(templates).format(x=x, y=y, n=rng.randint(0, 4)))
        p = problem({n: range(rng.randint(2, 4)) for n in names}, constraints,
                    " + ".join(rng.sample(names, 2)))
        result = solve(p)
        assert (result.decidability, result.minimal_evidence_sets) == brute_force(p)
        seen.add(result.decidability)
    assert len(seen) == 3
