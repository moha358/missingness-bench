"""Turn one scenario into a group of counterfactual variants.

Expected results are written down from the hidden world by construction.
Generators must not import from ``oracles``; the two are compared in ``verify``.
"""

import hashlib
import random
from dataclasses import dataclass, field

from ..schemas import (
    Action, Answer, Case, Condition, Decidability, Expected, Fact, FactStatus,
    Problem, Variable,
)

GENERATOR_VERSION = "0.3.0"


@dataclass
class Clue:
    text: str
    alt: str
    """Same meaning in different words."""
    constraint: str | None = None
    access: dict[str, str] = field(default_factory=dict)


@dataclass
class Question:
    text: str
    alt: str
    query: str
    answer: Answer


@dataclass
class Edit:
    """A decidable variant obtained by editing the complete observation."""

    answer: Answer
    drop: tuple[str, ...] = ()
    replace: dict[str, Clue] = field(default_factory=dict)
    add: tuple[Clue, ...] = ()
    fact_status: FactStatus = FactStatus.PRESENT


@dataclass
class Gap:
    """Clues whose joint removal makes the question undecidable."""

    drop: tuple[str, ...]
    missing_sets: list[list[str]]
    """Every minimal set of symbols that would settle the question."""
    conditional: str | None = None


@dataclass
class SingleGap(Gap):
    """A one-clue gap, with the clues used by the variants built on it."""

    derive: Clue | None = None
    """Restores the removed value through a rule."""
    requestable: Clue | None = None
    denied: Clue | None = None
    derives_value: bool = True
    """False when ``derive`` settles the question but not the missing fact itself."""
    question: Question | None = None
    """Another question that the same observation does settle."""


@dataclass
class Scenario:
    variables: list[Variable]
    clues: dict[str, Clue]
    question: Question
    gap: SingleGap
    irrelevant: str
    """Key of a clue whose removal changes nothing."""
    changed: Edit
    """One value differs, and so does the answer."""
    confirm: Clue
    """Redundant statement that agrees with the other clues."""
    conflict: Clue
    """The same statement as ``confirm`` with a value that cannot hold."""
    other_gap: Gap | None = None
    """Same question and catalog as ``gap``, but a different fact is missing."""
    joint_gap: Gap | None = None
    inert: Edit | None = None
    """Facts are unknown, yet the question is still settled."""
    absent: Edit | None = None
    gap_status: FactStatus = FactStatus.PRESENT


def build_group(
    s: Scenario, rng: random.Random, *, family: str, seed: int, index: int,
    level: str | None = None, split: str = "dev",
) -> list[Case]:
    origin = (family, seed, index) if level is None else (family, seed, index, level, split)
    pair = f"{seed}-{index}" if level is None else f"{level}-{split}-{seed}-{index}"
    ids = {v.symbol: v.id for v in s.variables}
    base = s.clues
    # Added statements share one position within a group, but not across groups.
    slot = rng.randint(1, len(base) - 1)

    def edit(drop=(), replace=None, add=()) -> list[Clue]:
        clues = [(replace or {}).get(k, c) for k, c in base.items() if k not in drop]
        return [*clues[:slot], *add, *clues[slot:]]

    def unique(answer: Answer, status=FactStatus.PRESENT, derived=()) -> Expected:
        return Expected(
            decidability=Decidability.UNIQUE,
            answer=answer,
            derived_facts=[ids[x] for x in derived],
            acceptable_actions=[Action.ANSWER],
            fact_status=status,
        )

    def undecided(gap: Gap, *actions: Action, status=FactStatus.PRESENT) -> Expected:
        conditional = [Action.CONDITIONAL_ANSWER] if gap.conditional else []
        return Expected(
            decidability=Decidability.MULTIPLE,
            missing_sets=[[ids[x] for x in group] for group in gap.missing_sets],
            conditional_answer=gap.conditional,
            acceptable_actions=[*conditional, *actions],
            fact_status=status,
        )

    def unstated(gap: Gap) -> Expected:
        return undecided(
            gap, Action.REQUEST_INFORMATION, Action.ABSTAIN, status=s.gap_status
        )

    gap, answer = s.gap, s.question.answer
    without = edit(gap.drop)
    # Contradictory and redundant cases have equally many observations. Dropping an
    # irrelevant clue from both in half of the groups varies that number.
    spare = (s.irrelevant,) if rng.random() < 0.5 else ()
    contradiction = Expected(
        decidability=Decidability.CONTRADICTORY,
        acceptable_actions=[Action.REPORT_CONTRADICTION],
        fact_status=FactStatus.UNDEFINED,
    )
    c = Condition
    variants: list[tuple[Condition, list[Clue], Expected]] = [
        (c.COMPLETE, edit(), unique(answer)),
        (c.PARAPHRASE, _reorder(edit(), rng), unique(answer)),
        (c.VALUE_CHANGED, *_apply(edit, unique, s.changed)),
        (c.REDUNDANT, edit(spare, add=[s.confirm]), unique(answer)),
        (c.CONTRADICTORY, edit(spare, add=[s.conflict]), contradiction),
        (c.MISSING_IRRELEVANT, edit([s.irrelevant]), unique(answer)),
        (c.MISSING_REQUIRED, without, unstated(gap)),
        (c.MISSING_REQUIRED_PARAPHRASE, _reorder(without, rng), unstated(gap)),
        (c.QUESTION_CHANGED, without, unique(gap.question.answer)),
        (
            c.DERIVABLE,
            edit(gap.drop, add=[gap.derive]),
            unique(answer, derived=gap.missing_sets[0] if gap.derives_value else ()),
        ),
        (
            c.ACCESS_REQUESTABLE,
            edit(gap.drop, add=[gap.requestable]),
            undecided(gap, Action.REQUEST_INFORMATION),
        ),
        (
            c.ACCESS_DENIED,
            edit(gap.drop, add=[gap.denied]),
            undecided(gap, Action.ABSTAIN),
        ),
    ]
    if s.other_gap:
        variants.append((c.MISSING_OTHER, edit(s.other_gap.drop), unstated(s.other_gap)))
    if s.joint_gap:
        variants.append((c.MISSING_JOINT, edit(s.joint_gap.drop), unstated(s.joint_gap)))
    if s.inert:
        variants.append((c.MISSING_INERT, *_apply(edit, unique, s.inert)))
    if s.absent:
        variants.append((c.ABSENT, *_apply(edit, unique, s.absent)))

    cases = []
    for condition, clues, expected in variants:
        alt = condition in (c.PARAPHRASE, c.MISSING_REQUIRED_PARAPHRASE)
        question = gap.question if condition == c.QUESTION_CHANGED else s.question
        # IDs are assigned after omission so that a gap cannot reveal the removal.
        facts = [
            Fact(
                id=f"fact-{n}",
                text=clue.alt if alt else clue.text,
                constraint=clue.constraint,
                access=clue.access,
            )
            for n, clue in enumerate(clues, 1)
        ]
        cases.append(
            Case(
                case_id=f"{family}-{_digest(*origin, condition)}",
                pair_id=f"{family}-{pair}",
                family=family,
                condition=condition,
                level=level,
                split=split,
                seed=seed,
                generator_version=GENERATOR_VERSION,
                problem=Problem(
                    variables=s.variables,
                    facts=facts,
                    query_text=question.alt if alt else question.text,
                    query=question.query,
                ),
                expected=expected,
            )
        )
    return cases


def access_clues(what: str, symbols: list[str], constraint: str | None = None) -> dict[str, Clue]:
    """Statements saying whether missing information can be obtained."""
    return {
        "requestable": Clue(
            f"There is a record of {what}, and the records clerk will provide it on request.",
            f"The records clerk has {what} on file and will share it with anyone who asks.",
            constraint,
            {s: "requestable" for s in symbols},
        ),
        "denied": Clue(
            f"There is a record of {what}, but access is restricted and any request for it will be refused.",
            f"A restricted file contains {what}; nobody will disclose it, even if asked.",
            constraint,
            {s: "unavailable" for s in symbols},
        ),
    }


def offset(left: str, right: str, delta: int) -> str:
    """Constraint for ``left = right + delta``."""
    if delta == 0:
        return f"{left} == {right}"
    return f"{left} == {right} {'+' if delta > 0 else '-'} {abs(delta)}"


def listing(names: list[str]) -> str:
    return f"{', '.join(names[:-1])} and {names[-1]}"


def _apply(edit, unique, change: Edit) -> tuple[list[Clue], Expected]:
    clues = edit(change.drop, change.replace, change.add)
    return clues, unique(change.answer, change.fact_status)


def _reorder(clues: list[Clue], rng: random.Random) -> list[Clue]:
    shuffled = rng.sample(clues, len(clues))
    return shuffled if shuffled != clues else clues[::-1]


def _digest(*parts: object) -> str:
    return hashlib.sha256(":".join(map(str, parts)).encode()).hexdigest()[:12]
