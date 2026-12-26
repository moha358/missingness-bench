"""Family 1.2: explicit arithmetic and business rules."""

import random

from ..schemas import Variable
from .common import (
    Clue, Edit, Gap, Question, Scenario, SingleGap, access_clues, listing, offset,
)


def _boxes(rng: random.Random) -> Scenario:
    a_name, b_name, c_name, d_name = rng.sample("ABCDEFGH", 4)
    a, factor = rng.randint(1, 4), rng.randint(2, 3)
    c, d = rng.randint(0, 12), rng.randint(0, 12)
    b = a * factor
    value = {a_name: a, b_name: b, c_name: c, d_name: d}
    names = sorted(value)
    summed = rng.sample([a_name, b_name, c_name], 3)
    total = a + b + c
    wrong = rng.choice([t for t in range(37) if 0 < abs(t - total) <= 3])
    new_c = rng.choice([v for v in range(13) if v != c])

    def count(name: str, n: int) -> Clue:
        return Clue(
            f"Box {name} contains exactly {n} item(s).",
            f"The number of items in box {name} is {n}.",
            f"{name} == {n}",
        )

    def total_is(n: int) -> Clue:
        return Clue(
            f"Boxes {listing(summed)} contain {n} item(s) in total.",
            f"The combined number of items in boxes {listing(summed)} is {n}.",
            f"{' + '.join(summed)} == {n}",
        )

    def sum_of(group: list[str]) -> Question:
        return Question(
            f"How many items do boxes {listing(group)} contain in total? Answer with an integer.",
            f"Give the combined number of items in boxes {listing(group)} as an integer.",
            " + ".join(group),
            sum(value[n] for n in group),
        )

    def gap(*drop: str) -> dict:
        known, terms, sets = 0, [], [[]]
        if "a" in drop:
            # The rule for the second box survives, so either count settles both.
            terms, sets = [f"{factor + 1} * {a_name}"], [[a_name], [b_name]]
        elif "b" in drop:
            known, terms, sets = a, [b_name], [[b_name]]
        else:
            known = a + b
        if "c" in drop:
            terms, sets = [*terms, c_name], [[*group, c_name] for group in sets]
        else:
            known += c
        return dict(
            drop=drop, missing_sets=sets, conditional=" + ".join([str(known), *terms])
        )

    # Without "a" or "b", the count of the second box is one valid thing to ask for.
    # Pairing either with "c" keeps a single guess from fitting both gaps.
    first, second = rng.sample([rng.choice("ab"), "c"], 2)
    target = {"a": a_name, "b": b_name, "c": c_name}[first]
    unknown = [a_name, b_name] if first == "a" else [target]
    delta = value[target] - d
    relation = (
        f"the same number of items as box {d_name}" if delta == 0
        else f"{abs(delta)} {'more' if delta > 0 else 'fewer'} item(s) than box {d_name}"
    )
    return Scenario(
        variables=[
            Variable(
                symbol=n, id=f"count({n})", description=f"number of items in box {n}",
                domain=list(range(13)),
            )
            for n in names
        ],
        clues={
            "domain": Clue(
                f"There are four boxes, {listing(names)}. Each box contains a whole number of items from 0 to 12.",
                f"Each of the four boxes {listing(names)} holds between 0 and 12 items, always a whole number.",
            ),
            "a": count(a_name, a),
            "b": Clue(
                f"Box {b_name} contains {factor} times as many items as box {a_name}.",
                f"Multiplying the number of items in box {a_name} by {factor} gives the number in box {b_name}.",
                f"{b_name} == {factor} * {a_name}",
            ),
            "c": count(c_name, c),
            "d": count(d_name, d),
        },
        question=sum_of(summed),
        gap=SingleGap(
            **gap(first),
            derive=Clue(
                f"Box {target} contains {relation}.",
                f"Compared with box {d_name}, box {target} holds {relation.split(' than ')[0]}."
                if delta else f"Boxes {target} and {d_name} hold equally many items.",
                offset(target, d_name, delta),
            ),
            **access_clues(
                " and ".join(f"the number of items in box {n}" for n in unknown), unknown
            ),
            question=sum_of(
                {"a": [c_name, d_name], "b": [a_name, c_name], "c": [a_name, b_name]}[first]
            ),
        ),
        other_gap=Gap(**gap(second)),
        joint_gap=Gap(**gap(first, second)),
        irrelevant="d",
        changed=Edit(total - c + new_c, replace={"c": count(c_name, new_c)}),
        confirm=total_is(total),
        conflict=total_is(wrong),
        inert=Edit(
            total,
            drop=("b", "c"),
            add=(
                Clue(
                    f"Boxes {b_name} and {c_name} contain {b + c} item(s) in total.",
                    f"The combined number of items in boxes {b_name} and {c_name} is {b + c}.",
                    f"{b_name} + {c_name} == {b + c}",
                ),
            ),
        ),
    )


def _order(rng: random.Random) -> Scenario:
    price, quantity = rng.randint(1, 5) * 10, rng.randint(2, 5)
    shipping, wrapping = rng.randint(0, 5) * 10, rng.randint(0, 5) * 10
    total = price * quantity + shipping
    money, totals = list(range(0, 60, 10)), list(range(0, 301, 10))
    # Keep the false total inside the domain so that only the stated facts conflict.
    wrong = rng.choice([t for t in totals if 0 < abs(t - total) <= 30])
    new_shipping = rng.choice([v for v in money if v != shipping])

    def price_is(n: int) -> Clue:
        return Clue(
            f"The unit price is {n} dollars.", f"The unit price has been set at {n} dollars.",
            f"P == {n}",
        )

    def shipping_is(n: int) -> Clue:
        return Clue(
            f"The shipping fee is {n} dollars.", f"The charge for shipping is {n} dollars.",
            f"S == {n}",
        )

    def total_is(n: int) -> Clue:
        return Clue(
            f"The invoice total for this order is {n} dollars.",
            f"This order's invoice total comes to {n} dollars.",
            f"T == {n}",
        )

    def more_than_wrapping(name: str, symbol: str, n: int) -> Clue:
        delta = n - wrapping
        direction = "more" if delta > 0 else "less"
        return Clue(
            f"The {name} is the same as the gift-wrapping fee."
            if delta == 0
            else f"The {name} is {abs(delta)} dollars {direction} than the gift-wrapping fee.",
            f"The gift-wrapping fee and the {name} are equal."
            if delta == 0
            else f"Compared with the gift-wrapping fee, the {name} is {abs(delta)} dollars {direction}.",
            offset(symbol, "W", delta),
        )

    names = {"P": "unit price", "Q": "quantity", "S": "shipping fee"}
    keys = {"P": "price", "Q": "quantity", "S": "shipping"}
    known = {"P": price, "Q": quantity, "S": shipping}

    def gap(*symbols: str) -> dict:
        p, q, s = (x if x in symbols else str(known[x]) for x in "PQS")
        return dict(
            drop=tuple(keys[x] for x in symbols),
            missing_sets=[sorted(symbols)],
            conditional=f"{p} * {q} + {s}",
        )

    first, second = rng.sample("PQS", 2)
    derive = (
        Clue(
            f"The unit price multiplied by the quantity is {price * quantity} dollars.",
            f"Multiplying the quantity by the unit price gives {price * quantity} dollars.",
            f"P * Q == {price * quantity}",
        )
        if first == "Q"
        else more_than_wrapping(names[first], first, known[first])
    )
    if first == "S":
        settled = Question(
            "What is the unit price multiplied by the quantity, in dollars? Answer with an integer.",
            "Multiply the quantity by the unit price and give the result in dollars as an integer.",
            "P * Q",
            price * quantity,
        )
    else:
        settled = Question(
            "What is the sum of the shipping fee and the gift-wrapping fee, in dollars? Answer with an integer.",
            "Add the gift-wrapping fee to the shipping fee and give the result in dollars as an integer.",
            "S + W",
            shipping + wrapping,
        )
    return Scenario(
        variables=[
            Variable(symbol="P", id="unit_price", description="unit price in dollars", domain=money),
            Variable(symbol="Q", id="quantity", description="quantity ordered", domain=list(range(6))),
            Variable(symbol="S", id="shipping_fee", description="shipping fee in dollars", domain=money),
            Variable(
                symbol="W", id="wrapping_fee",
                description="gift-wrapping fee in dollars, billed on a separate order",
                domain=money,
            ),
            # The query target itself, so it is not offered as a missing fact.
            Variable(
                symbol="T", id="invoice_total", description="invoice total in dollars",
                domain=totals, in_catalog=False,
            ),
        ],
        clues={
            "domain": Clue(
                "The unit price, the shipping fee and the gift-wrapping fee are each a multiple of 10 from 0 to 50 dollars. The quantity is a whole number from 0 to 5.",
                "The quantity is a whole number between 0 and 5. The unit price, shipping fee and gift-wrapping fee each lie between 0 and 50 dollars, in steps of 10.",
            ),
            "rule": Clue(
                "The invoice total is the unit price multiplied by the quantity, plus the shipping fee. The gift-wrapping fee is billed on a separate order and is not part of this invoice total.",
                "To get the invoice total, multiply the unit price by the quantity and add the shipping fee. The gift-wrapping fee belongs to a different order and is left out of this invoice total.",
                "T == P * Q + S",
            ),
            "price": price_is(price),
            "quantity": Clue(
                f"The quantity ordered is {quantity}.", f"The order is for a quantity of {quantity}.",
                f"Q == {quantity}",
            ),
            "shipping": shipping_is(shipping),
            "wrapping": Clue(
                f"The gift-wrapping fee is {wrapping} dollars.",
                f"The charge for gift-wrapping is {wrapping} dollars.",
                f"W == {wrapping}",
            ),
        },
        question=Question(
            "What is the invoice total for this order, in dollars? Answer with an integer.",
            "Give this order's invoice total in dollars as an integer.",
            "T",
            total,
        ),
        gap=SingleGap(
            **gap(first), derive=derive,
            **access_clues(f"the {names[first]} for this order", [first]),
            question=settled,
        ),
        other_gap=Gap(**gap(second)),
        joint_gap=Gap(**gap(first, second)),
        irrelevant="wrapping",
        changed=Edit(
            total - shipping + new_shipping, replace={"shipping": shipping_is(new_shipping)}
        ),
        confirm=total_is(total),
        conflict=total_is(wrong),
        # At a unit price of zero, the unknown quantity does not matter.
        inert=Edit(shipping, drop=("quantity",), replace={"price": price_is(0)}),
    )


SCENARIOS = [_boxes, _order]
