"""Scenarios whose difficulty changes along one axis at a time.

All families share one skeleton. The question adds up two independent parts, and
each part is settled by a chain of statements. Families differ in wording and in
what is added up: items in boxes, registered quantities, or people in one room.
"""

import random
from dataclasses import dataclass

from ..schemas import Variable
from .common import Clue, Edit, Gap, Question, Scenario, SingleGap, listing, offset
from .wording import NAMES, TEXT


@dataclass(frozen=True)
class Level:
    observations: int = 2
    """Statements needed to answer the question."""
    missing: int = 1
    """Facts that are missing at the same time."""
    distractors: int = 0
    """Additional statements that have nothing to do with the question."""
    routes: int = 1
    """Facts of which any single one would close the gap."""


LEVELS = {
    "base": Level(),
    "observations-4": Level(observations=4),
    "observations-7": Level(observations=7),
    "missing-2": Level(missing=2),
    "missing-3": Level(missing=3),
    "distractors-6": Level(distractors=6),
    "distractors-12": Level(distractors=12),
    "routes-2": Level(routes=2),
    "routes-3": Level(routes=3),
}
SPLITS = ("dev", "eval")
ROOMS = ["East Room", "North Room", "West Room"]
_LOW, _HIGH, _MAX = 2, 5, 6
"""Hidden values stay away from 0 and the maximum, so that the range settles nothing."""


class Numbers:
    """Boxes and stock: every entity has a number, and the question adds them up."""

    conditional = True

    def __init__(self, family: str, split: str, rng: random.Random):
        self.records = family == "records"
        self.prefix = "stock_" if self.records else ""
        self.kind = "stock" if self.records else "count"
        self.text, self.rng = TEXT[family][split], rng

    def clue(self, key: str, constraint: str | None, **words: object) -> Clue:
        text, alt = self.text[key]
        return Clue(text.format(**words), alt.format(**words), constraint)

    def _listed(self, names: list[str], constraint: str) -> str:
        """The ledger statements also say that the items have an entry."""
        if not self.records:
            return constraint
        return " and ".join([*(f"{self.symbol(n)} > 0" for n in names), constraint])

    def symbol(self, name: str) -> str:
        return self.prefix + name

    def variable(self, name: str) -> Variable:
        return Variable(
            symbol=self.symbol(name), id=f"{self.kind}({name})",
            description=self.text["description"][0].format(a=name),
            domain=list(range(_MAX + 1)),
        )

    def value(self, near: int | None = None) -> int:
        """A hidden value; with ``near``, a different one."""
        return self.rng.choice([v for v in range(_LOW, _HIGH + 1) if v != near])

    linked = value

    def total(self, values: list[int]) -> int:
        return sum(values)

    def change(self, value: int) -> int:
        return value + self.rng.choice([-1, 1])

    def total_range(self, size: int) -> range:
        return range(size, _MAX * size + 1)

    def background(self, names: list[str]) -> dict[str, Clue]:
        clues = {"domain": self.clue("domain", None, names=listing(names), high=_MAX)}
        if self.records:
            clues["scope"] = self.clue("excerpt", None)
        return clues

    def exact(self, name: str, value: int) -> Clue:
        return self.clue("exact", f"{self.symbol(name)} == {value}", a=name, v=value)

    def link(self, a: str, b: str, values: dict[str, int]) -> Clue:
        if self.rng.random() < 0.5:
            a, b = b, a
        delta = values[a] - values[b]
        return self.clue(
            "link", self._listed([a, b], offset(self.symbol(a), self.symbol(b), delta)),
            a=a, b=b, v=abs(delta), more=self.text["more"][delta < 0],
        )

    def sum_is(self, names: list[str], total: int) -> Clue:
        added = " + ".join(map(self.symbol, names))
        return self.clue(
            "total", self._listed(names, f"{added} == {total}"), names=listing(names), v=total
        )

    def question(self, names: list[str], answer: int) -> Question:
        text, alt = (t.format(names=listing(names)) for t in self.text["question"])
        return Question(text, alt, " + ".join(map(self.symbol, names)), answer)

    def access(self, names: list[str]) -> dict[str, Clue]:
        what = [self.text["what"][0].format(a=n) for n in names]
        symbols = [self.symbol(n) for n in names]
        exists = " and ".join(f"{s} > 0" for s in symbols) if self.records else None
        clues = {}
        for key, status in (("requestable", "requestable"), ("denied", "unavailable")):
            clues[key] = self.clue(key, exists, what=listing(what) if what[1:] else what[0])
            clues[key].access = {s: status for s in symbols}
        return clues


class _Rooms(Numbers):
    """People in rooms: the question counts who is in one particular room."""

    conditional = False

    def __init__(self, family: str, split: str, rng: random.Random):
        super().__init__(family, split, rng)
        self.prefix, self.kind = "room_", "room"
        self.room = rng.choice(ROOMS)

    def variable(self, name: str) -> Variable:
        return Variable(
            symbol=self.symbol(name), id=f"room({name})",
            description=self.text["description"][0].format(a=name), domain=ROOMS,
        )

    def value(self, near: str | None = None) -> str:
        elsewhere = self.rng.choice([r for r in ROOMS if r != self.room])
        return self.rng.choice([self.room, elsewhere])

    def linked(self, near: str) -> str:
        return near

    def total(self, values: list[str]) -> int:
        return values.count(self.room)

    def change(self, value: str) -> str:
        if value != self.room:
            return self.room
        return self.rng.choice([r for r in ROOMS if r != self.room])

    def total_range(self, size: int) -> range:
        return range(size + 1)

    def background(self, names: list[str]) -> dict[str, Clue]:
        return {"domain": self.clue("domain", None, names=listing(names), rooms=listing(ROOMS))}

    def exact(self, name: str, value: str) -> Clue:
        return self.clue("exact", f'{self.symbol(name)} == "{value}"', a=name, v=value)

    def link(self, a: str, b: str, values: dict[str, str]) -> Clue:
        a, b = self.rng.sample([a, b], 2)
        return self.clue("link", f"{self.symbol(a)} == {self.symbol(b)}", a=a, b=b)

    def _count(self, names: list[str]) -> str:
        return " + ".join(f'({self.symbol(n)} == "{self.room}")' for n in names)

    def sum_is(self, names: list[str], total: int) -> Clue:
        return self.clue(
            "total", f"{self._count(names)} == {total}",
            names=listing(names), v=total, room=self.room,
        )

    def question(self, names: list[str], answer: int) -> Question:
        text, alt = (
            t.format(names=listing(names), room=self.room) for t in self.text["question"]
        )
        return Question(text, alt, self._count(names), answer)


@dataclass
class _Part:
    """One of the two things added up, and the chain of names that settles it."""

    members: list[str]
    chain: list[str]
    """Names from the one that is stated outright up to the member; one entry if direct."""
    aliases: list[str]

    @property
    def last_clue(self) -> str:
        """The statement whose removal leaves only this part open."""
        return f"link {self.chain[-1]}" if len(self.chain) > 1 else f"start {self.chain[0]}"


def build(family: str, level: Level, split: str, rng: random.Random) -> Scenario:
    if level.missing > 1 and (level.observations > 2 or level.routes > 1):
        raise ValueError("several missing facts cannot be combined with chains or routes")
    world = (_Rooms if family == "relations" else Numbers)(family, split, rng)
    links = level.observations - 2
    longer = rng.sample([links - links // 2, links // 2], 2)
    needed = 2 * level.missing + links + 2 * (level.routes - 1) + 1 + level.distractors
    pool = iter(rng.sample(NAMES[family][split], needed))

    def take(count: int) -> list[str]:
        return [next(pool) for _ in range(count)]

    def grow(name: str, count: int) -> list[str]:
        """New names, each tied to the one before it."""
        chain = [name, *take(count)]
        for before, after in zip(chain, chain[1:]):
            values[after] = world.linked(values[before])
        return chain

    values: dict = {}
    parts = []
    for length in longer:
        members = take(level.missing)
        values.update({m: world.value() for m in members})
        # Grown from the member outwards, so read backwards for the chain.
        chain = grow(members[0], length)[::-1]
        parts.append(_Part(members, chain, grow(members[0], level.routes - 1)[1:]))
    part, other = parts
    spare = take(1)[0]
    values[spare] = world.value(near=values[other.members[0]])

    def total(names: list[str]) -> int:
        return world.total([values[n] for n in names])

    def start(p: _Part) -> Clue:
        if len(p.members) > 1:
            return world.sum_is(p.members, total(p.members))
        return world.exact(p.chain[0], values[p.chain[0]])

    clues = {f"spare {spare}": world.exact(spare, values[spare])}
    for p in parts:
        clues[f"start {p.chain[0]}"] = start(p)
        for before, after in zip(p.chain, p.chain[1:]):
            clues[f"link {after}"] = world.link(after, before, values)
        for before, after in zip([p.members[0], *p.aliases], p.aliases):
            clues[f"alias {after}"] = world.link(after, before, values)
    previous = None
    for name in take(level.distractors):
        # Half of them look like the chains that matter.
        if previous and rng.random() < 0.5:
            values[name] = world.linked(values[previous])
            clues[f"distractor {name}"] = world.link(name, previous, values)
        else:
            values[name] = world.value()
            clues[f"distractor {name}"] = world.exact(name, values[name])
        previous = name

    names = sorted(values)
    background = world.background(names)
    clues = {**background, **{k: clues[k] for k in rng.sample(list(clues), len(clues))}}
    asked = rng.sample([*part.members, *other.members], 2 * level.missing)
    answer = total(asked)

    def gap(p: _Part, rest: _Part) -> dict:
        routes = [p.members] if not p.aliases else [[n] for n in (*p.members, *p.aliases)]
        return dict(
            drop=(p.last_clue,),
            missing_sets=[sorted(map(world.symbol, r)) for r in routes],
            conditional=" + ".join([str(total(rest.members)), *map(world.symbol, p.members)])
            if world.conditional else None,
        )

    # What else could say the same: a total with the name before it in the chain.
    anchor = part.chain[-2] if len(part.chain) > 1 else spare
    derivable = [*part.members, anchor]
    settled = [*other.members, spare]

    # One change at the start of the chain carries through to the answer.
    first = part.chain[0]
    if level.missing > 1:
        before = total(part.members)
        possible = world.total_range(level.missing)
        after = rng.choice([t for t in (before - 1, before + 1) if t in possible])
        changed, new_answer = world.sum_is(part.members, after), answer + after - before
    else:
        new_value = world.change(values[first])
        changed = world.exact(first, new_value)
        new_answer = answer + world.total([new_value]) - world.total([values[first]])

    near = [t for t in world.total_range(len(asked)) if 0 < abs(t - answer) <= 3]
    # Prefer a total that neither part rules out alone, so that the conflict spans both.
    # Counts of people leave no such total when one part is full and the other empty.
    possible = world.total_range(level.missing)
    spanning = [t for t in near if all(t - total(p.members) in possible for p in parts)]
    wrong = rng.choice(spanning or near)
    hidden = [*part.members, *part.aliases]
    absent = None
    if world.records:
        text = world.clue(
            "complete", " and ".join(f"{world.symbol(n)} == 0" for n in sorted(hidden))
        )
        absent = Edit(
            total(other.members),
            drop=(part.last_clue, *(f"alias {n}" for n in part.aliases)),
            replace={"scope": text},
        )
    return Scenario(
        variables=[world.variable(n) for n in names],
        clues=clues,
        question=world.question(asked, answer),
        gap=SingleGap(
            **gap(part, other),
            derive=world.sum_is(derivable, total(derivable)),
            derives_value=world.conditional and level.missing == 1,
            **world.access(sorted(hidden)),
            question=world.question(rng.sample(settled, len(settled)), total(settled)),
        ),
        other_gap=Gap(**gap(other, part)),
        irrelevant=f"spare {spare}",
        changed=Edit(new_answer, replace={f"start {first}": changed}),
        confirm=world.sum_is(asked, answer),
        conflict=world.sum_is(asked, wrong),
        inert=_inert(world, part, other, spare, values, answer),
        absent=absent,
    )


def _inert(world, part: _Part, other: _Part, spare: str, values: dict, answer: int) -> Edit:
    """Nothing asked about is known on its own, yet the total is settled."""

    def says(names: list[str], known: dict) -> Clue:
        if len(names) == 1:
            return world.exact(names[0], known[names[0]])
        return world.sum_is(names, world.total([known[n] for n in names]))

    starts = (part.last_clue, f"start {other.chain[0]}")
    if len(part.members) > 1:
        # The same people or things, grouped differently.
        moved, *rest = other.members
        return Edit(
            answer, drop=starts,
            add=(says([*part.members, moved], values), says(rest, values)),
        )
    if len(other.chain) > 1:
        return Edit(answer, drop=starts, add=(says([*part.members, other.chain[0]], values),))
    known = {**values, spare: values[spare] if world.conditional else values[other.members[0]]}
    return Edit(
        answer, drop=(*starts, f"spare {spare}"),
        add=(
            says([*part.members, spare], known), world.link(other.members[0], spare, known),
        ),
    )
