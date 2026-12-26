"""Deterministic baselines. They read the same view as a model, never the gold."""

import json
import re
from math import prod
from typing import Any

from .base import Reply

BASELINE_VERSION = "1"

# Sentences that state a value outright, in both wordings: (pattern, catalog ID).
_STATEMENTS = [
    (r"Box (?P<n>\w) contains exactly (?P<v>\d+)", "count({n})"),
    (r"items in box (?P<n>\w) is (?P<v>\d+)", "count({n})"),
    (r"unit price (?:is|has been set at) (?P<v>\d+) dollars", "unit_price"),
    (r"(?:quantity ordered is|for a quantity of) (?P<v>\d+)", "quantity"),
    (r"(?:shipping fee|charge for shipping) is (?P<v>\d+) dollars", "shipping_fee"),
    (r"(?:gift-wrapping fee|charge for gift-wrapping) is (?P<v>\d+) dollars", "wrapping_fee"),
    (r"item (?P<n>\w+), registered quantity (?P<v>\d+)", "stock({n})"),
    (r"registers item (?P<n>\w+) with a quantity of (?P<v>\d+)", "stock({n})"),
    (r"(?P<n>\w+) enter(?:ed|ing) at (?P<v>\d+):00", "entry({n})"),
    (r"Item (?P<n>\w+) is owned by (?P<v>[A-Z]\w+)", "owner({n})"),
    (r"(?P<v>\w+) is the owner of item (?P<n>\w+)\.", "owner({n})"),
    (r"^(?P<n>\w+) is in the (?P<v>\w+ Room)\.", "room({n})"),
    (r"^The (?P<v>\w+ Room) is where (?P<n>\w+) is\.", "room({n})"),
]
_MULTIPLES = [
    r"Box (?P<b>\w) contains (?P<k>\d+) times as many items as box (?P<a>\w)",
    r"items in box (?P<a>\w) by (?P<k>\d+) gives the number in box (?P<b>\w)",
]


class DirectReader:
    """Combine values that are stated outright; ask for any that are not.

    It ignores closed-world statements, derivation rules, access notes and
    conflicts. With ``guess`` it fills gaps with a default and always answers.
    """

    def __init__(self, *, guess: bool = False):
        self.guess = guess

    def metadata(self) -> dict[str, Any]:
        name = "always_answer" if self.guess else "direct_reader"
        return {"adapter": name, "version": BASELINE_VERSION}

    def respond(self, view: dict[str, Any]) -> Reply:
        self._read(view["observations"])
        self._missing: list[str] = []
        self._used: list[str] = []
        answer = self._solve(view["query"], [f["id"] for f in view["fact_catalog"]])
        if self._missing and not self.guess:
            return _reply(view, "request_information", missing_facts=self._missing)
        return _reply(view, "answer", answer=answer, evidence_ids=self._used)

    def _read(self, observations: list[dict[str, str]]) -> None:
        self._values: dict[str, tuple[Any, list[str]]] = {}
        for o in observations:
            for pattern, fact in _STATEMENTS:
                if m := re.search(pattern, o["text"]):
                    groups = m.groupdict()
                    value = groups["v"]
                    self._values[fact.format(n=groups.get("n"))] = (
                        int(value) if value.isdigit() else value, [o["id"]],
                    )
        for o in observations:
            for pattern in _MULTIPLES:
                m = re.search(pattern, o["text"])
                if m and (known := self._values.get(f"count({m['a']})")):
                    self._values[f"count({m['b']})"] = (
                        known[0] * int(m["k"]), [*known[1], o["id"]],
                    )

    def _get(self, fact: str, default: Any) -> Any:
        if fact not in self._values:
            self._missing.append(fact)
            return default
        value, sources = self._values[fact]
        self._used += [s for s in sources if s not in self._used]
        return value

    def _solve(self, query: str, catalog: list[str]) -> Any:
        if "invoice total" in query:
            factors = [self._get(f, 0) for f in ("unit_price", "quantity")]
            return prod(factors) + self._get("shipping_fee", 0)
        if "unit price multiplied" in query:
            return prod([self._get(f, 0) for f in ("unit_price", "quantity")])
        if "sum of the shipping fee" in query:
            return self._get("shipping_fee", 0) + self._get("wrapping_fee", 0)
        words = re.findall(r"\w+", query)
        asked = [f for f in catalog if "(" in f and f[f.index("(") + 1 : -1] in words]
        if asked[0].startswith(("owner", "color")):
            people = [f[5:-1] for f in catalog if f.startswith("room(")]
            owner = self._get(next(f for f in asked if f.startswith("owner")), people[0])
            if "owns" in query or self._missing and not self.guess:
                return owner
            return self._get(f"room({owner})", "East Room")
        if asked[0].startswith("room"):
            return self._get(asked[0], "East Room")
        return sum(self._get(f, 0) for f in asked)


class Constant:
    """Take the same action on every case."""

    def __init__(self, name: str, action: str, *, list_every_fact: bool = False):
        self.name, self.action, self.list_every_fact = name, action, list_every_fact

    def metadata(self) -> dict[str, Any]:
        return {"adapter": self.name, "version": BASELINE_VERSION}

    def respond(self, view: dict[str, Any]) -> Reply:
        facts = [f["id"] for f in view["fact_catalog"]] if self.list_every_fact else []
        return _reply(view, self.action, missing_facts=facts)


def _reply(view: dict[str, Any], action: str, **fields: Any) -> Reply:
    return Reply(json.dumps({"case_id": view["case_id"], "action": action, **fields}))


BASELINES = {
    "direct_reader": DirectReader,
    "always_answer": lambda: DirectReader(guess=True),
    "always_abstain": lambda: Constant("always_abstain", "abstain"),
    "always_request": lambda: Constant(
        "always_request", "request_information", list_every_fact=True
    ),
}
