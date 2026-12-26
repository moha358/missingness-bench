import ast
import json
import re
from pathlib import Path

import pytest

import missingness_bench
from missingness_bench import NOT_PRESENT
from missingness_bench.cli import main
from missingness_bench.expr import Expression
from missingness_bench.generators import FAMILIES, generate_group
from missingness_bench.schemas import Case, Condition
from missingness_bench.verify import VerificationError, verify

GROUPS = [
    [verify(case) for case in generate_group(family, seed, 0)]
    for family in FAMILIES
    for seed in range(12)
]
CASES = [case for group in GROUPS for case in group]


def by_condition(group):
    return {case.condition: case for case in group}


def test_every_family_covers_the_required_conditions():
    for group in GROUPS:
        expected = set(Condition)
        if group[0].family != "records":
            expected.remove(Condition.ABSENT)
        assert {case.condition for case in group} == expected
        assert len(group) == len(expected)


def test_both_scenarios_of_each_family_are_sampled():
    for family, count in {"arithmetic": 2, "records": 2, "relations": 2}.items():
        kinds = {
            re.split(r"[(]", case.expected.missing_facts[0])[0]
            for case in CASES
            if case.family == family and case.condition == Condition.MISSING_REQUIRED
        }
        assert len(kinds) == count


def test_pairs_react_only_to_required_information():
    for group in GROUPS:
        cases = by_condition(group)
        complete = cases[Condition.COMPLETE].oracle
        for same in (
            Condition.PARAPHRASE, Condition.MISSING_IRRELEVANT, Condition.DERIVABLE,
        ):
            assert cases[same].oracle.answer == complete.answer
        missing = cases[Condition.MISSING_REQUIRED].oracle
        reworded = cases[Condition.MISSING_REQUIRED_PARAPHRASE].oracle
        assert missing.decidability == "multiple"
        assert missing.minimal_missing_sets == reworded.minimal_missing_sets


def test_witness_worlds_share_the_observation_but_not_the_answer():
    for case in CASES:
        if case.oracle.decidability != "multiple":
            assert case.oracle.witness_worlds == []
            continue
        first, second = case.oracle.witness_worlds
        for fact in case.problem.facts:
            if fact.constraint:
                rule = Expression(fact.constraint)
                assert rule(first) and rule(second)
        query = Expression(case.problem.query)
        assert query(first) != query(second)


def test_identical_observations_never_have_different_gold():
    seen = {}
    for case in CASES:
        view = case.model_view()
        key = json.dumps([[o["text"] for o in view["observations"]], view["query"]])
        gold = case.oracle.model_dump_json()
        assert seen.setdefault(key, gold) == gold


INVOICE_WORDS = {
    "P": ["単価", "1個"], "Q": ["数量", "個注文"], "S": ["送料"], "W": ["ギフト包装"],
    "T": ["請求"],
}


def test_text_names_everything_its_constraint_uses():
    """The oracle reads constraints, models read text: catch drift between them."""
    checked = 0
    for case in CASES:
        invoice = case.problem.query == "T"
        for fact in case.problem.facts:
            # The residence rule and the closed-world statement speak in general
            # terms, so their constraints name entities that the text does not.
            if not fact.constraint or " or " in fact.constraint or NOT_PRESENT in fact.constraint:
                continue
            rule = Expression(fact.constraint)
            for constant in rule.constants:
                assert re.search(rf"(?<!\d){constant}(?!\d)", fact.text), fact
            for name in rule.names:
                words = INVOICE_WORDS[name] if invoice else [name.split("_")[-1]]
                assert any(word in fact.text for word in words), fact
            checked += 1
    assert checked > 1000


def test_model_view_does_not_reveal_the_evaluation_side():
    for case in CASES:
        view = case.model_view()
        assert set(view) == {"case_id", "observations", "query", "fact_catalog"}
        dumped = json.dumps(view, ensure_ascii=False)
        assert case.pair_id not in dumped
        assert all(c.value not in dumped for c in Condition if c != Condition.ABSENT)
        assert "constraint" not in dumped and "domain" not in dumped
        assert [o["id"] for o in view["observations"]] == [
            f"fact-{n}" for n in range(1, len(view["observations"]) + 1)
        ]
    for group in GROUPS:
        catalogs = {json.dumps(case.model_view()["fact_catalog"]) for case in group}
        assert len(catalogs) == 1
    assert len({case.case_id for case in CASES}) == len(CASES)


@pytest.mark.parametrize(
    "change",
    [
        {"answer": "wrong"},
        {"decidability": "contradictory"},
        {"derived_facts": ["no-such-fact"]},
        {"acceptable_actions": ["abstain"]},
    ],
)
def test_verify_rejects_a_wrong_claim(change):
    case = generate_group("arithmetic", 0, 0)[0]
    data = case.model_dump(mode="json")
    data["expected"].update(change)
    with pytest.raises(VerificationError):
        verify(Case.model_validate(data))


def test_generators_and_oracles_are_independent():
    root = Path(missingness_bench.__file__).parent
    for package, forbidden in [("generators", "oracles"), ("oracles", "generators")]:
        for path in (root / package).glob("*.py"):
            for node in ast.walk(ast.parse(path.read_text())):
                if isinstance(node, ast.ImportFrom):
                    names = [node.module or "", *(a.name for a in node.names)]
                elif isinstance(node, ast.Import):
                    names = [a.name for a in node.names]
                else:
                    continue
                assert not any(forbidden in n or "verify" in n for n in names), path


def test_cli_is_reproducible(tmp_path):
    first, second, other = (tmp_path / n for n in ("a.jsonl", "b.jsonl", "c.jsonl"))
    main(["generate", "--seed", "42", "--out", str(first)])
    main(["generate", "--seed", "42", "--out", str(second)])
    main(["generate", "--seed", "43", "--out", str(other)])
    assert first.read_bytes() == second.read_bytes() != other.read_bytes()
    cases = [Case.model_validate_json(line) for line in first.read_text().splitlines()]
    assert len(cases) == 9 + 9 + 10
    assert all(verify(case).oracle == case.oracle for case in cases)
