"""The contradiction experiment: matched cases, and an analysis with known results."""

import json
import re
from collections import Counter

import pytest

from missingness_bench.cli import main
from missingness_bench.contradictions import fisher, holm, render, sign_test
from missingness_bench.evaluator import score
from missingness_bench.expr import Expression
from missingness_bench.generators import (
    CONTRADICTION_FAMILIES, GRID, generate_contradiction_group,
)
from missingness_bench.generators.contradiction import QUESTIONS
from missingness_bench.prompt import PROMPTS
from missingness_bench.schemas import Condition as C
from missingness_bench.schemas import OracleResult
from missingness_bench.verify import verify

GROUPS = {
    (family, cell, index): [
        # Six names make a large world space. The questions share the observations, so
        # one question of one group has to do; "generate" checks every released case.
        verify(case) if cell[0] < 6 or (index == 0 and n < 2) else case
        for n, case in enumerate(generate_contradiction_group(family, 9, index, cell))
    ]
    for family in CONTRADICTION_FAMILIES
    for cell in GRID
    for index in range(2)
}
CASES = [case for group in GROUPS.values() for case in group]


def test_one_conflict_that_needs_every_statement():
    checked = Counter()
    for (_, (_, needed), _), group in GROUPS.items():
        for case in group:
            if case.oracle and case.condition == C.CONTRADICTORY:
                assert [len(s) for s in case.oracle.minimal_evidence_sets] == [needed + 1]
                checked[case.level] += 1
    assert len(checked) == len(GRID)


def test_questions_share_observations_and_versions_differ_in_one_statement():
    for (_, (names, _), _), group in GROUPS.items():
        assert [(c.pair_id.rsplit("-", 1)[1], c.condition) for c in group] == [
            (q, condition) for q in QUESTIONS for condition in (C.REDUNDANT, C.CONTRADICTORY)
        ]
        for condition in (C.REDUNDANT, C.CONTRADICTORY):
            shown = {
                json.dumps(c.model_view()["observations"])
                for c in group if c.condition == condition
            }
            assert len(shown) == 1
        true, false = group[:2]
        differing = [
            (a, b) for a, b in zip(true.problem.facts, false.problem.facts, strict=True) if a != b
        ]
        assert len(differing) == 1
        values = [int(f.constraint.rsplit("== ", 1)[1]) for f in differing[0]]
        assert abs(values[0] - values[1]) == 1
        assert values[0] == true.expected.answer
        # The stated question adds up exactly the names in the stated total.
        assert true.problem.query in differing[0][0].constraint
        assert len(Expression(true.problem.query).names) == names


def test_stated_total_alternates_between_the_halves():
    for (_, _, index), group in GROUPS.items():
        facts = [f for f in group[0].problem.facts if f.constraint]
        place, = (
            i for i, f in enumerate(facts) if f not in group[1].problem.facts
        )
        assert (place >= len(facts) / 2) == bool(index % 2)


def test_text_says_what_the_constraint_says():
    for case in CASES:
        for fact in case.problem.facts:
            rule = Expression(fact.constraint or "0 == 0")
            words = [n.split("_")[-1] for n in rule.names] + [c for c in rule.constants if c]
            assert all(re.search(rf"\b{w}\b", fact.text) for w in words), fact


def test_ids_are_unique_and_the_design_is_not_shown():
    assert len({c.case_id for c in CASES}) == len(CASES)
    for case in CASES:
        shown = json.dumps(case.model_view())
        assert not any(w in shown for w in (*QUESTIONS, case.level, "contradict"))


def test_prompt_3_changes_one_line():
    second, third = (PROMPTS[v].splitlines() for v in ("2", "3"))
    differing = [(a, b) for a, b in zip(second, third, strict=True) if a != b]
    assert len(differing) == 1
    before, after = differing[0]
    assert before.startswith('- "report_contradiction"') and after.startswith(before)


def test_exact_tests_against_hand_calculations():
    assert sign_test(0, 0) == 1
    assert sign_test(5, 0) == 2 / 32
    assert sign_test(1, 4) == pytest.approx(2 * 6 / 32)
    # Tea tasting: 3 of 4 against 1 of 4.
    assert fisher(3, 4, 1, 4) == pytest.approx(34 / 70)
    assert fisher(4, 4, 0, 4) == pytest.approx(2 / 70)
    assert holm([0.01, 0.04, 0.03, 0.5]) == pytest.approx([0.04, 0.09, 0.09, 0.5])


def with_claimed_gold(case):
    """Scoring needs a gold standard; for the unverified cases take the claim."""
    claim = case.expected
    gold = OracleResult(
        oracle_version="claim", decidability=claim.decidability, answer=claim.answer,
        acceptable_actions=claim.acceptable_actions,
    )
    return case if case.oracle else case.model_copy(update={"oracle": gold})


def run(version, hit):
    results = []
    for case in CASES:
        reply = {"case_id": case.case_id, "action": "answer", "answer": 0}
        if case.condition == C.REDUNDANT:
            reply["answer"] = case.expected.answer
        elif hit(case):
            reply = {"case_id": case.case_id, "action": "report_contradiction"}
        results.append(score(with_claimed_gold(case), json.dumps(reply)))
    header = {"cases_sha256": "-", "system": {"model": "test", "prompt_version": version}}
    return header, results


def test_analysis_finds_a_planted_effect_and_only_that():
    everything = run("3", lambda case: True)
    text = render(CASES, [run("2", lambda c: not c.pair_id.endswith("-stated")), everything])
    planned = {line[2:4]: line for line in text.splitlines() if line.startswith("| H")}
    assert "| 100% (36/36) | 0% (0/36) | +100.0 points |" in planned["H1"]
    assert planned["H1"].endswith("yes |") and planned["H4"].endswith("yes |")
    assert planned["H2"].endswith("no |") and planned["H3"].endswith("no |")
    names = render(CASES, [run("2", lambda c: "names-6" not in c.level), everything])
    planned = {line[2:4]: line for line in names.splitlines() if line.startswith("| H")}
    assert "100% (12/12) | 0% (0/12)" in planned["H2"] and planned["H2"].endswith("yes |")
    assert planned["H1"].endswith("no |") and planned["H3"].endswith("no |")


def test_analysis_rejects_runs_that_do_not_match():
    base, clear = run("2", bool), run("3", bool)
    with pytest.raises(ValueError, match="prompt"):
        render(CASES, [base, base])
    other = ({**clear[0], "system": {**clear[0]["system"], "model": "other"}}, clear[1])
    with pytest.raises(ValueError, match="more than the prompt"):
        render(CASES, [base, other])


def test_cli_generates_the_experiment(tmp_path):
    out = tmp_path / "cases.jsonl"
    with pytest.raises(SystemExit, match="only for"):
        main(["generate", "--family", "relations", "--seed", "1", "--level", "contradiction",
              "--out", str(out)])
    assert not out.exists()
