"""Rules that ignore the reasoning a question needs must not find the answer.

Findings A to C of docs/planning/stage1-review.md. The assertions rest on matched
cases, not on tuned thresholds. For the measured scores, run this file:

    uv run python tests/test_shortcuts.py
"""

import re
from collections import Counter, defaultdict

from missingness_bench.generators import FAMILIES, generate_group
from missingness_bench.generators.common import GENERATOR_VERSION
from missingness_bench.schemas import Condition as C

GROUPS = [
    generate_group(family, seed, index)
    for family in FAMILIES
    for seed in range(100)
    for index in range(len(FAMILIES[family]))
]


def by_condition(group):
    return {case.condition: case for case in group}


def scenario(case):
    kind = case.problem.variables[0].id.split("(")[0]
    lookup = case.problem.query in {v.symbol for v in case.problem.variables if v.in_catalog}
    return f"{kind}, lookup" if lookup and kind in ("stock", "entry") else kind


def counts_by_size():
    """A: (scenario, number of observations) -> [contradictory, all]."""
    cells = defaultdict(lambda: [0, 0])
    for group in GROUPS:
        name = scenario(group[0])
        for case in group:
            cell = cells[name, len(case.problem.facts)]
            cell[0] += case.condition == C.CONTRADICTORY
            cell[1] += 1
    return cells


def guess_missing(view):
    """B: the rule from the review, reading only the question and the catalog."""
    ids = [entry["id"] for entry in view["fact_catalog"]]
    if "shipping_fee" in ids:
        return "shipping_fee"
    names = {re.split(r"[()]", i)[1]: i for i in ids}
    asked = [w for w in re.findall(r"\w+", view["query"]) if w in names]
    return names[asked[2] if len(asked) > 2 else asked[0]]


def most_frequent_room(view):
    """C: the room mentioned most often, first mention winning ties."""
    text = " ".join(o["text"] for o in view["observations"])
    return Counter(re.findall(r"\w+ Room", text)).most_common(1)[0][0]


def test_observation_count_does_not_single_out_contradictions():
    for group in GROUPS:
        cases = by_condition(group)
        contradictory, control = cases[C.CONTRADICTORY], cases[C.REDUNDANT]
        differing = [
            (a.text, b.text)
            for a, b in zip(
                contradictory.problem.facts, control.problem.facts, strict=True
            )
            if a != b
        ]
        assert len(differing) == 1
    sizes = defaultdict(set)
    for (name, size), (contradictory, total) in counts_by_size().items():
        assert contradictory * 2 <= total
        if contradictory:
            sizes[name].add(size)
    assert all(len(s) > 1 for s in sizes.values())


def test_question_and_catalog_do_not_reveal_the_missing_fact():
    pairs = 0
    for group in GROUPS:
        cases = by_condition(group)
        if C.MISSING_OTHER not in cases:
            assert "lookup" in scenario(group[0])
            continue
        first, second = cases[C.MISSING_REQUIRED], cases[C.MISSING_OTHER]
        for key in ("query", "fact_catalog"):
            assert first.model_view()[key] == second.model_view()[key]
        assert not (
            {frozenset(s) for s in first.expected.missing_sets}
            & {frozenset(s) for s in second.expected.missing_sets}
        )
        pairs += 1
    assert pairs == 400


def test_room_sentences_do_not_reveal_the_answer():
    for group in GROUPS:
        if group[0].family != "relations":
            continue
        cases = by_condition(group)
        views = [cases[c].model_view() for c in (C.COMPLETE, C.VALUE_CHANGED)]
        first, second = (
            [o["text"] for o in v["observations"] if "Room" in o["text"]] for v in views
        )
        assert first == second
        assert most_frequent_room(views[0]) == most_frequent_room(views[1])
        assert cases[C.COMPLETE].expected.answer != cases[C.VALUE_CHANGED].expected.answer


def test_same_observation_needs_different_responses():
    for group in GROUPS:
        cases = by_condition(group)
        missing, changed = cases[C.MISSING_REQUIRED], cases[C.QUESTION_CHANGED]
        assert missing.model_view()["observations"] == changed.model_view()["observations"]
        assert missing.expected.decidability == "multiple"
        assert changed.expected.decidability == "unique"


def report():
    print(f"generator {GENERATOR_VERSION}, {sum(map(len, GROUPS))} cases")
    print("A  observations -> contradictory / all")
    for (name, size), (contradictory, total) in sorted(counts_by_size().items()):
        print(f"   {name}, {size}: {contradictory}/{total}")
    b, c = defaultdict(Counter), defaultdict(Counter)
    for group in GROUPS:
        for case in group:
            view = case.model_view()
            if case.expected.missing_sets and case.family != "relations":
                hit = [guess_missing(view)] in case.expected.missing_sets
                b[scenario(case)][hit] += 1
            if (
                case.family == "relations" and case.expected.answer is not None
                and case.condition != C.QUESTION_CHANGED
            ):
                c[case.condition.value][most_frequent_room(view) == case.expected.answer] += 1
    for title, table in (("B  missing fact guessed", b), ("C  most frequent room", c)):
        print(title)
        for name, score in table.items():
            print(f"   {name}: {score[True]}/{score.total()}")
        hits = sum(s[True] for s in table.values())
        print(f"   all: {hits}/{sum(s.total() for s in table.values())}")


if __name__ == "__main__":
    report()
