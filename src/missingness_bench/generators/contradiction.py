"""Cases that test when a system overlooks a contradiction.

Design: docs/planning/contradiction-design.md. One group shares its observations.
A statement of the total is either true (``redundant``) or off by one
(``contradictory``), and each version is asked three questions. The pair ID ends in
the kind of question, so that a pair is the two versions under one question.
"""

import hashlib
import random

from ..schemas import Action, Case, Condition, Decidability, Expected, Fact, FactStatus, Problem
from .common import Clue
from .leveled import Numbers
from .wording import NAMES

CONTRADICTION_VERSION = "contradiction-0.1.0"
CONTRADICTION_FAMILIES = ("arithmetic", "records")
"""Counting people is left out: a full or empty room can settle a conflict early."""
QUESTIONS = ("stated", "one_step", "unneeded")
"""The stated total is the answer, is one addition away from it, or is not needed."""
# (names in the question, statements needed) -> names covered by each statement of a
# number. Any statements beyond these relate one name to another.
GRID = {
    (2, 2): (1, 1), (2, 4): (1, 1), (2, 6): (1, 1),
    (4, 2): (2, 2), (4, 4): (1, 1, 1, 1), (4, 6): (1, 1, 1, 1),
    (6, 2): (3, 3), (6, 4): (2, 2, 1, 1), (6, 6): (1, 1, 1, 1, 1, 1),
}


def level_name(names: int, observations: int) -> str:
    return f"names-{names}-observations-{observations}"


def generate_contradiction_group(
    family: str, seed: int, index: int, cell: tuple[int, int], split: str = "dev"
) -> list[Case]:
    if family not in CONTRADICTION_FAMILIES:
        raise ValueError(f"contradiction cases exist only for {', '.join(CONTRADICTION_FAMILIES)}")
    level = level_name(*cell)
    rng = random.Random(f"contradiction:{family}:{seed}:{index}:{level}:{split}")
    world = Numbers(family, split, rng)
    sizes, links = GRID[cell], cell[1] - len(GRID[cell])
    pool = iter(rng.sample(NAMES[family][split], cell[0] + links + 1))
    values: dict[str, int] = {}

    def new(near: int | None = None) -> str:
        name = next(pool)
        values[name] = world.value(near)
        return name

    parts, stated = [], []
    for position, size in enumerate(sizes):
        part = [new() for _ in range(size)]
        parts.append(part)
        if size > 1:
            stated.append(world.sum_is(part, sum(values[n] for n in part)))
            continue
        # The chains of two names share the additional statements equally.
        end = part[0]
        for _ in range(links // 2 if position < 2 else 0):
            before = new(near=values[end])
            stated.append(world.link(end, before, values))
            end = before
        stated.append(world.exact(end, values[end]))
    spare = new()
    stated.append(world.exact(spare, values[spare]))
    rng.shuffle(stated)

    asked = rng.sample([n for part in parts for n in part], cell[0])
    total = sum(values[n] for n in asked)
    # Hidden values keep a distance of one from the ends of the range. Without any one
    # of the statements, a total that is off by one is therefore possible.
    totals = {
        Condition.REDUNDANT: world.sum_is(asked, total),
        Condition.CONTRADICTORY: world.sum_is(asked, total + rng.choice([-1, 1])),
    }
    half = (len(stated) + 1) // 2
    slot = rng.randrange(half) + (len(stated) + 1 - half if index % 2 else 0)
    questions = {
        "stated": asked,
        "one_step": [*asked, spare],
        "unneeded": [*rng.choice(parts), spare],
    }
    names = sorted(values)
    background = list(world.background(names).values())
    cases = []
    for kind in QUESTIONS:
        answer = sum(values[n] for n in questions[kind])
        question = world.question(questions[kind], answer)
        for condition, added in totals.items():
            clues = [*background, *stated[:slot], added, *stated[slot:]]
            cases.append(Case(
                case_id=f"{family}-{_digest(family, seed, index, level, split, kind, condition)}",
                pair_id=f"{family}-{level}-{split}-{seed}-{index}-{kind}",
                family=family, condition=condition, level=level, split=split, seed=seed,
                generator_version=CONTRADICTION_VERSION,
                problem=Problem(
                    variables=[world.variable(n) for n in names],
                    facts=_facts(clues), query_text=question.text, query=question.query,
                ),
                expected=_expected(condition, answer),
            ))
    return cases


def _facts(clues: list[Clue]) -> list[Fact]:
    return [
        Fact(id=f"fact-{n}", text=clue.text, constraint=clue.constraint)
        for n, clue in enumerate(clues, 1)
    ]


def _expected(condition: Condition, answer: int) -> Expected:
    if condition == Condition.REDUNDANT:
        return Expected(
            decidability=Decidability.UNIQUE, answer=answer,
            acceptable_actions=[Action.ANSWER], fact_status=FactStatus.PRESENT,
        )
    return Expected(
        decidability=Decidability.CONTRADICTORY,
        acceptable_actions=[Action.REPORT_CONTRADICTION], fact_status=FactStatus.UNDEFINED,
    )


def _digest(*parts: object) -> str:
    text = ":".join(map(str, ("contradiction", *parts)))
    return hashlib.sha256(text.encode()).hexdigest()[:12]
