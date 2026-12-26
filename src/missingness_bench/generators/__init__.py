import random

from ..schemas import Case
from . import arithmetic, records, relations
from .common import build_group

FAMILIES = {
    "relations": relations.SCENARIOS,
    "arithmetic": arithmetic.SCENARIOS,
    "records": records.SCENARIOS,
}


def generate_group(family: str, seed: int, index: int) -> list[Case]:
    """Generate one counterfactual group. Scenarios of a family alternate by index."""
    rng = random.Random(f"{family}:{seed}:{index}")
    scenarios = FAMILIES[family]
    scenario = scenarios[index % len(scenarios)](rng)
    return build_group(scenario, rng, family=family, seed=seed, index=index)


__all__ = ["FAMILIES", "generate_group"]
