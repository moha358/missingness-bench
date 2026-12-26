"""Family 1.1: attributes and relations between fictional entities."""

import random

from ..schemas import Variable
from .common import (
    Clue, Edit, Gap, Question, Scenario, SingleGap, access_clues, listing,
)

PEOPLE = ["Nelvo", "Tarik", "Osmi", "Perrin", "Quilda", "Ruvane", "Sefko", "Ulmet"]
ITEMS = ["Dovar", "Ibrix", "Kestu", "Lomra", "Morbel", "Zephin"]
ROOMS = ["East Room", "West Room", "South Room", "North Room", "Central Room"]
COLORS = ["red", "blue", "green"]


def _location(rng: random.Random) -> Scenario:
    owner, *others = rng.sample(PEOPLE, 3)
    item, sibling = rng.sample(ITEMS, 2)
    room, second_room, third_room = rng.sample(ROOMS, 3)
    # How the others are placed must not reveal the owner's room.
    layout = rng.choice(["one shares the owner's room", "all apart", "others share"])
    rooms_of_others = {
        "one shares the owner's room": [room, second_room],
        "all apart": [second_room, third_room],
        "others share": [second_room, second_room],
    }[layout]
    location = {owner: room, **dict(zip(others, rooms_of_others))}
    sibling_owner = rng.choice([owner, *others])
    color = rng.choice(COLORS)
    people, rooms = sorted(location), sorted([room, second_room, third_room])
    new_owner = rng.choice([p for p in others if location[p] != room])

    own, own_sibling, loc = f"owner_{item}", f"owner_{sibling}", f"location_{item}"

    def owned_by(thing: str, person: str) -> Clue:
        return Clue(
            f"Item {thing} is owned by {person}.", f"{person} is the owner of item {thing}.",
            f'owner_{thing} == "{person}"',
        )

    def is_in(person: str, r: str) -> Clue:
        return Clue(
            f"{person} is in the {r}.", f"The {r} is where {person} is.",
            f'room_{person} == "{r}"',
        )

    def kept_in(r: str) -> Clue:
        return Clue(
            f"Item {item} is kept in the {r}.", f"The {r} is where item {item} is kept.",
            f'{loc} == "{r}"',
        )

    clues = {
        "domain": Clue(
            f"The only people are {listing(people)}, and the only rooms are the {listing(rooms)}. "
            "Each person is in exactly one room, several people may be in the same room, and each item is owned by exactly one of these people.",
            f"There are three rooms, the {listing(rooms)}, and three people, {listing(people)}. "
            "Every item has exactly one owner among these people, and every person is in exactly one of these rooms, which may hold more than one person.",
        ),
        "rule": Clue(
            f"Item {item} is kept in the same room as its owner.",
            f"The room that holds item {item} is the room its owner is in.",
            " and ".join(f'({own} != "{p}" or {loc} == room_{p})' for p in people),
        ),
        "owner": owned_by(item, owner),
        "sibling": owned_by(sibling, sibling_owner),
        **{f"room_{p}": is_in(p, location[p]) for p in rng.sample(people, 3)},
        "color": Clue(
            f"Item {item} is {color}.", f"The color of item {item} is {color}.",
            f'color_{item} == "{color}"',
        ),
    }

    if sibling_owner == owner:
        derive_owner = Clue(
            f"Item {item} and item {sibling} have the same owner.",
            f"Whoever owns item {sibling} also owns item {item}.",
            f"{own} == {own_sibling}",
        )
    else:
        x, y = sorted(others)
        derive_owner = Clue(
            f"Item {item} is owned by neither {x} nor {y}.",
            f"Neither {x} nor {y} is the owner of item {item}.",
            f'{own} != "{x}" and {own} != "{y}"',
        )
    if layout == "one shares the owner's room":
        derive_room = Clue(
            f"{owner} and {others[0]} are in the same room.",
            f"The room {others[0]} is in is also the room {owner} is in.",
            f"room_{owner} == room_{others[0]}",
        )
    elif layout == "all apart":
        x, y, z = people
        derive_room = Clue(
            f"No two of {listing(people)} are in the same room.",
            f"{listing(people)} are all in different rooms.",
            f"room_{x} != room_{y} and room_{x} != room_{z} and room_{y} != room_{z}",
        )
    else:
        x, y = sorted([second_room, third_room])
        derive_room = Clue(
            f"{owner} is in neither the {x} nor the {y}.",
            f"Neither the {x} nor the {y} is where {owner} is.",
            f'room_{owner} != "{x}" and room_{owner} != "{y}"',
        )

    someone = rng.choice(people)
    owner_room = f"room_{owner}"
    gaps = [
        SingleGap(
            drop=("owner",), missing_sets=[[own]], derive=derive_owner,
            **access_clues(f"who owns item {item}", [own]),
            question=Question(
                f"Which room is {someone} in? Answer with the name of the room.",
                f"Name the room that {someone} is in.",
                f"room_{someone}", location[someone],
            ),
        ),
        SingleGap(
            drop=(owner_room,), missing_sets=[[owner_room]], conditional=owner_room,
            derive=derive_room,
            **access_clues(f"which room {owner} is in", [owner_room]),
            question=Question(
                f"Who owns item {item}? Answer with the name of the person.",
                f"Name the person who is the owner of item {item}.",
                own, owner,
            ),
        ),
    ]
    rng.shuffle(gaps)
    return Scenario(
        variables=[
            *(
                Variable(
                    symbol=f"owner_{i}", id=f"owner({i})", description=f"owner of item {i}",
                    domain=people,
                )
                for i in sorted([item, sibling])
            ),
            *(
                Variable(
                    symbol=f"room_{p}", id=f"room({p})", description=f"room {p} is in",
                    domain=rooms,
                )
                for p in people
            ),
            Variable(
                symbol=f"color_{item}", id=f"color({item})",
                description=f"color of item {item}", domain=COLORS,
            ),
            # The query target itself: listing it would make "ask for the answer" valid.
            Variable(
                symbol=loc, id=f"location({item})", description=f"room item {item} is kept in",
                domain=rooms, in_catalog=False,
            ),
        ],
        clues=clues,
        question=Question(
            f"Which room is item {item} kept in? Answer with the name of the room.",
            f"Name the room where item {item} is kept.",
            loc, room,
        ),
        gap=gaps[0],
        other_gap=gaps[1],
        joint_gap=Gap(drop=("owner", owner_room), missing_sets=[[own, owner_room]]),
        irrelevant=rng.choice([*(f"room_{p}" for p in others), "color", "sibling"]),
        # The sentences about rooms stay identical; only the owner differs.
        changed=Edit(location[new_owner], replace={"owner": owned_by(item, new_owner)}),
        confirm=kept_in(room),
        conflict=kept_in(rng.choice([second_room, third_room])),
        # When everyone is in one room, the unknown owner does not matter.
        inert=Edit(
            room, drop=("owner",), replace={f"room_{p}": is_in(p, room) for p in people}
        ),
    )


SCENARIOS = [_location]
