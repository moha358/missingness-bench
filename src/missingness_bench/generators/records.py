"""Family 1.3: closed-world records versus partial excerpts."""

import random
from collections.abc import Callable
from dataclasses import dataclass

from .. import NOT_PRESENT
from ..schemas import FactStatus, Variable
from .common import (
    Clue, Edit, Gap, Question, Scenario, SingleGap, access_clues, listing, offset,
)

ITEMS = ["Dovar", "Ibrix", "Kestu", "Lomra", "Morbel", "Zephin"]
PEOPLE = ["Nelvo", "Tarik", "Osmi", "Perrin", "Quilda", "Ruvane"]


def _scope(book: str) -> Clue:
    return Clue(
        f"The entries shown here are an excerpt from the {book}; there may be other entries that are not shown.",
        f"Only part of the {book} is shown here, and it may contain further entries.",
    )


def _closed(book: str, meaning: str, constraint: str) -> Clue:
    return Clue(
        f"The entries shown here are the complete {book}; {meaning}.",
        f"Nothing has been left out of the {book} shown here; {meaning}.",
        constraint,
    )


def _quantity_row(name: str, n: int) -> Clue:
    return Clue(
        f"Stock ledger entry: item {name}, registered quantity {n}.",
        f"The stock ledger registers item {name} with a quantity of {n}.",
        f"stock_{name} == {n}",
    )


def _quantity_offset(a: str, b: str, delta: int, guard: str = "") -> Clue:
    more = "more" if delta > 0 else "less"
    return Clue(
        f"Items {a} and {b} are both in the stock ledger, and their registered quantities are equal."
        if delta == 0
        else f"Items {a} and {b} are both in the stock ledger, and the registered quantity of item {a} is {abs(delta)} {more} than that of item {b}.",
        f"The stock ledger registers items {a} and {b} with the same quantity."
        if delta == 0
        else f"In the stock ledger, which includes both items, item {a} has a registered quantity {abs(delta)} {more} than item {b}.",
        guard + offset(f"stock_{a}", f"stock_{b}", delta),
    )


@dataclass(frozen=True)
class Lookup:
    names: list[str]
    values: list[int]
    symbol: str
    book: str
    domain: Callable[[str], tuple[str, str]]
    closed_meaning: str
    description: str
    row: Callable[[str, int], Clue]
    audit: Callable[[str, int], tuple[str, str]]
    compare: Callable[[str, str, int, str], Clue]
    question: Callable[[str], tuple[str, str]]


def _entry_offset(a: str, b: str, delta: int, guard: str = "") -> Clue:
    order = "after" if delta > 0 else "before"
    return Clue(
        f"{a} and {b} both entered that day, at the same hour."
        if delta == 0
        else f"{a} and {b} both entered that day, and {a} entered {abs(delta)} hour(s) {order} {b}.",
        f"On that day {a}'s entry was at the same hour as {b}'s entry."
        if delta == 0
        else f"On that day {a}'s entry came {abs(delta)} hour(s) {order} {b}'s entry.",
        guard + offset(f"entry_{a}", f"entry_{b}", delta),
    )


STOCK = Lookup(
    names=ITEMS,
    values=list(range(1, 10)),
    symbol="stock",
    book="stock ledger",
    domain=lambda names: (
        f"The items considered are {names}. An item has at most one entry in the stock ledger, and its registered quantity is a whole number from 1 to 9.",
        f"Only items {names} are considered. No item appears in the stock ledger more than once, and every registered quantity is a whole number between 1 and 9.",
    ),
    closed_meaning="any item without an entry is not registered",
    description="registered quantity of item {n} in the stock ledger",
    row=_quantity_row,
    audit=lambda n, v: (
        f"An audit confirmed that the registered quantity of item {n} in the stock ledger is {v}.",
        f"According to a confirmed audit, the stock ledger's registered quantity for item {n} is {v}.",
    ),
    compare=_quantity_offset,
    question=lambda n: (
        f"What is the registered quantity of item {n} in the stock ledger? Answer with an integer, or with {NOT_PRESENT} if the item is not registered.",
        f"Give the quantity registered for item {n} in the stock ledger as an integer. If the item is not registered, answer {NOT_PRESENT}.",
    ),
)
ENTRY = Lookup(
    names=PEOPLE,
    values=list(range(8, 19)),
    symbol="entry",
    book="entry log for that day",
    domain=lambda names: (
        f"The people considered are {names}. Each person entered at most once that day, exactly on the hour, from 8:00 to 18:00 (24-hour clock).",
        f"Only {names} are considered. Nobody entered more than once that day, and every entry was exactly on the hour between 8:00 and 18:00 (24-hour clock).",
    ),
    closed_meaning="anyone without an entry did not enter that day",
    description="hour at which {n} entered that day",
    row=lambda n, v: Clue(
        f"Entry log for that day: {n} entered at {v}:00.",
        f"The entry log for that day shows {n} entering at {v}:00.",
        f"entry_{n} == {v}",
    ),
    audit=lambda n, v: (
        f"An audit confirmed that {n} entered at {v}:00 that day.",
        f"According to a confirmed audit, {n}'s entry that day was at {v}:00.",
    ),
    compare=_entry_offset,
    question=lambda n: (
        f"At what hour did {n} enter that day? Answer with the hour as an integer (24-hour clock), or with {NOT_PRESENT} if {n} did not enter.",
        f"Give the hour of {n}'s entry that day as an integer (24-hour clock). If {n} did not enter, answer {NOT_PRESENT}.",
    ),
)


def _lookup(style: Lookup, rng: random.Random) -> Scenario:
    """Ask for one record. The missing fact is, by nature, the one asked about."""
    target, other, spare, unlisted = rng.sample(style.names, 4)
    names = sorted([target, other, spare, unlisted])
    value, other_value, spare_value = (rng.choice(style.values) for _ in range(3))
    wrong, new_value = (
        rng.choice([v for v in style.values if v != value]) for _ in range(2)
    )
    symbol = f"{style.symbol}_{target}"
    exists = f'{symbol} != "{NOT_PRESENT}"'

    def ask(name: str, answer: int) -> Question:
        return Question(*style.question(name), f"{style.symbol}_{name}", answer)

    def audit(v: int) -> Clue:
        return Clue(*style.audit(target, v), f"{symbol} == {v}")

    rows = [(target, value), (other, other_value), (spare, spare_value)]
    rng.shuffle(rows)
    closed = " and ".join(
        f'{style.symbol}_{n} == "{NOT_PRESENT}"' for n in sorted([target, unlisted])
    )
    return Scenario(
        variables=[
            Variable(
                symbol=f"{style.symbol}_{n}", id=f"{style.symbol}({n})",
                description=style.description.format(n=n),
                domain=[*style.values, NOT_PRESENT],
            )
            for n in names
        ],
        clues={
            "domain": Clue(*style.domain(listing(names))),
            "scope": _scope(style.book),
            **{n: style.row(n, v) for n, v in rows},
        },
        question=ask(target, value),
        gap=SingleGap(
            drop=(target,),
            missing_sets=[[symbol]],
            derive=style.compare(
                target, other, value - other_value,
                f'{style.symbol}_{other} != "{NOT_PRESENT}" and ',
            ),
            **access_clues(f"{target}'s entry in the {style.book}", [symbol], exists),
            question=ask(other, other_value),
        ),
        gap_status=FactStatus.INDISTINGUISHABLE,
        irrelevant=spare,
        changed=Edit(new_value, replace={target: style.row(target, new_value)}),
        confirm=audit(value),
        conflict=audit(wrong),
        absent=Edit(
            NOT_PRESENT,
            drop=(target,),
            replace={"scope": _closed(style.book, style.closed_meaning, closed)},
            fact_status=FactStatus.ABSENT,
        ),
    )


def _stock_lookup(rng: random.Random) -> Scenario:
    return _lookup(STOCK, rng)


def _entry_lookup(rng: random.Random) -> Scenario:
    return _lookup(ENTRY, rng)


def _stock_total(rng: random.Random) -> Scenario:
    """Ask for a total over several records, any of which may be missing."""
    summed = rng.sample(ITEMS, 4)
    spare = summed.pop()
    names = sorted([*summed, spare])
    value = {n: rng.randint(1, 9) for n in names}
    total = sum(value[n] for n in summed)
    wrong = rng.choice([t for t in range(3, 28) if 0 < abs(t - total) <= 3])
    first, second = rng.sample(summed, 2)
    third = next(n for n in summed if n not in (first, second))
    new_value = rng.choice([v for v in range(1, 10) if v != value[first]])

    def total_of(group: list[str]) -> Question:
        return Question(
            f"What is the total registered quantity of items {listing(group)} in the stock ledger? Count an item without an entry as 0. Answer with an integer.",
            f"Add up the quantities registered in the stock ledger for items {listing(group)}, using 0 for any item that has no entry. Answer with an integer.",
            " + ".join(f"stock_{n}" for n in group),
            sum(value[n] for n in group),
        )

    def audit(n: int) -> Clue:
        return Clue(
            f"An audit confirmed that the registered quantities of items {listing(summed)} in the stock ledger add up to {n}.",
            f"According to a confirmed audit, the stock ledger's quantities for items {listing(summed)} total {n}.",
            " + ".join(f"stock_{x}" for x in summed) + f" == {n}",
        )

    def gap(*missing: str) -> dict:
        known = sum(value[n] for n in summed if n not in missing)
        symbols = [f"stock_{n}" for n in missing]
        return dict(
            drop=missing, missing_sets=[sorted(symbols)],
            conditional=" + ".join([str(known), *symbols]),
        )

    pair = value[first] + value[second]
    return Scenario(
        variables=[
            Variable(
                symbol=f"stock_{n}", id=f"stock({n})",
                description=f"registered quantity of item {n} in the stock ledger (0 if it has no entry)",
                domain=list(range(10)),
            )
            for n in names
        ],
        clues={
            "domain": Clue(*STOCK.domain(listing(names))),
            "scope": _scope(STOCK.book),
            **{n: _quantity_row(n, value[n]) for n in rng.sample(names, 4)},
        },
        question=total_of(summed),
        gap=SingleGap(
            **gap(first),
            derive=_quantity_offset(
                first, spare, value[first] - value[spare],
                f"stock_{first} > 0 and stock_{spare} > 0 and ",
            ),
            **access_clues(
                f"{first}'s entry in the {STOCK.book}", [f"stock_{first}"],
                f"stock_{first} > 0",
            ),
            question=total_of(rng.sample([second, third], 2)),
        ),
        other_gap=Gap(**gap(second)),
        joint_gap=Gap(**gap(first, second)),
        irrelevant=spare,
        changed=Edit(
            total - value[first] + new_value,
            replace={first: _quantity_row(first, new_value)},
        ),
        confirm=audit(total),
        conflict=audit(wrong),
        inert=Edit(
            total,
            drop=(first, second),
            add=(
                Clue(
                    f"Items {first} and {second} are both in the stock ledger, and their registered quantities add up to {pair}.",
                    f"The stock ledger includes items {first} and {second}, whose registered quantities total {pair}.",
                    f"stock_{first} > 0 and stock_{second} > 0 and stock_{first} + stock_{second} == {pair}",
                ),
            ),
        ),
        absent=Edit(
            total - value[first],
            drop=(first,),
            replace={
                "scope": _closed(STOCK.book, STOCK.closed_meaning, f"stock_{first} == 0")
            },
        ),
    )


SCENARIOS = [_stock_total, _entry_lookup, _stock_lookup]
