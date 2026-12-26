"""Leveled scenarios: each setting moves one axis, and the splits share nothing."""

import json
import re

import pytest

from missingness_bench.cli import main
from missingness_bench.evaluator import score
from missingness_bench.expr import Expression
from missingness_bench.generators import (
    FAMILIES, LEVELS, generate_group, generate_leveled_group,
)
from missingness_bench.generators.wording import NAMES, TEXT
from missingness_bench.report import render
from missingness_bench.schemas import Condition as C
from missingness_bench.verify import verify

GROUPS = {
    (family, level, split): {
        case.condition: verify(case)
        for case in generate_leveled_group(family, 5, 0, level, split)
    }
    for family in FAMILIES
    for level in LEVELS
    for split in ("dev", "eval")
    # The largest world space is slow, and the wording does not depend on it.
    if not (level == "missing-3" and split == "eval")
}


@pytest.mark.parametrize("key", GROUPS, ids="-".join)
def test_each_setting_moves_only_its_own_axis(key):
    family, name, _ = key
    group, level = GROUPS[key], LEVELS[name]
    complete = group[C.COMPLETE]
    evidence = complete.oracle.minimal_evidence_sets
    assert [len(s) for s in evidence] == [level.observations]
    for condition in (C.MISSING_REQUIRED, C.MISSING_OTHER, C.ACCESS_DENIED):
        sets = group[condition].oracle.minimal_missing_sets
        assert [len(s) for s in sets] == [level.missing] * level.routes
    background = 2 if family == "records" else 1
    links_to_routes = 2 * (level.routes - 1)
    assert len(complete.problem.facts) == (
        background + level.observations + links_to_routes + 1 + level.distractors
    )


def test_every_condition_that_applies_is_present():
    for (family, _, _), group in GROUPS.items():
        assert set(C) - set(group) == {C.MISSING_JOINT} | (
            set() if family == "records" else {C.ABSENT}
        )


def test_a_wrong_total_conflicts_with_both_parts():
    """Only for numbers stated outright: elsewhere the range of a value can shorten it."""
    checked = 0
    for (family, name, _), group in GROUPS.items():
        if family == "relations" or LEVELS[name].observations > 2:
            continue
        sizes = {len(s) for s in group[C.CONTRADICTORY].oracle.minimal_evidence_sets}
        assert min(sizes) == LEVELS[name].observations + 1
        checked += 1
    assert checked > 20


def test_text_says_what_the_constraint_says():
    for group in GROUPS.values():
        for case in group.values():
            for fact in case.problem.facts:
                if not fact.constraint or case.condition == C.ABSENT:
                    continue
                rule = Expression(fact.constraint)
                for symbol in rule.names:
                    name = symbol.split("_")[-1]
                    assert re.search(rf"\b{name}\b", fact.text), fact
                for constant in rule.constants:
                    if constant != 0:
                        assert re.search(rf"\b{constant}\b", fact.text), fact


def test_splits_share_neither_names_nor_sentences():
    for family in FAMILIES:
        assert not set(NAMES[family]["dev"]) & set(NAMES[family]["eval"])
        dev, held_out = (
            {t for key, texts in TEXT[family][s].items() if key != "more" for t in texts}
            for s in ("dev", "eval")
        )
        assert not dev & held_out


def test_ids_are_unique_and_the_level_is_not_shown():
    cases = [case for group in GROUPS.values() for case in group.values()]
    cases += [case for family in FAMILIES for case in generate_group(family, 5, 0)]
    assert len({case.case_id for case in cases}) == len(cases)
    for case in cases:
        shown = json.dumps(case.model_view())
        assert shown.isascii() and case.pair_id not in shown
        assert not any(level in shown for level in LEVELS if level != "base")


def test_report_compares_levels():
    cases = [c for (_, _, split), g in GROUPS.items() if split == "dev" for c in g.values()]
    results = [score(c, json.dumps({"case_id": c.case_id, "action": "abstain"})) for c in cases]
    run = {"case_count": len(cases), "cases_sha256": "-", "system": {"adapter": "test"}}
    text = render([(run, results)])
    section = text.split("## By difficulty")[1].split("## Runs")[0]
    assert all(section.count(f"| `{level}` |") == len(FAMILIES) for level in LEVELS)


def test_cli_generates_levels(tmp_path):
    args = ["generate", "--family", "relations", "--seed", "1"]
    out = tmp_path / "cases.jsonl"
    main([*args, "--level", "all", "--split", "eval", "--out", str(out)])
    cases = [json.loads(line) for line in out.read_text().splitlines()]
    assert {c["level"] for c in cases} == set(LEVELS)
    assert {c["split"] for c in cases} == {"eval"}
    with pytest.raises(SystemExit, match="--level"):
        main([*args, "--split", "eval", "--out", str(tmp_path / "other.jsonl")])
