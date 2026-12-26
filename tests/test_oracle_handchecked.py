"""Small problems whose answers were worked out by hand, without the generators.

Sources: the box table in absence-bench-v0.1.md section 4.3 and the shipping
example in docs/research/research-vision.md, plus cases for the other axes.
"""

import pytest

from missingness_bench import NOT_PRESENT
from missingness_bench.expr import ExpressionError
from missingness_bench.oracles import solve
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
    wrong = ["10 + C", "A + B + C", "9", "9 + C - C"]
    result = solve(problem(BOXES, BOX_FACTS, "A + B + C"), ["9 + C", "C + 3 * 3", *wrong])
    assert result.decidability == "multiple"
    assert result.answer is None
    assert result.minimal_missing_sets == [["v(C)"]]
    assert result.conditional_answers == ["9 + C", "C + 3 * 3"]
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
    result = solve(problem(BOXES, BOX_FACTS, "A + B + C", access=access), ["9 + C"])
    assert set(result.acceptable_actions) == actions
    assert result.acceptable_requests == requests
    assert result.minimal_missing_sets == [["v(C)"]]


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
    result = solve(problem(BOXES, BOX_FACTS, "A"), max_worlds=100)
    assert result.decidability == "oracle_limit"
    assert result.acceptable_actions == []


def test_unknown_symbol_is_an_error_not_a_verdict():
    with pytest.raises(ExpressionError):
        solve(problem(BOXES, ["Q == 1"], "A"))
