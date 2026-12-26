import random

from ..schemas import Case
from . import arithmetic, records, relations
from .common import build_group
from .contradiction import CONTRADICTION_FAMILIES, GRID, generate_contradiction_group
from .leveled import LEVELS, SPLITS, build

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


def generate_leveled_group(
    family: str, seed: int, index: int, level: str, split: str = "dev"
) -> list[Case]:
    """Generate one group at a difficulty setting from ``LEVELS``."""
    rng = random.Random(f"{family}:{seed}:{index}:{level}:{split}")
    return build_group(
        build(family, LEVELS[level], split, rng), rng,
        family=family, seed=seed, index=index, level=level, split=split,
    )


__all__ = [
    "CONTRADICTION_FAMILIES", "FAMILIES", "GRID", "LEVELS", "SPLITS",
    "generate_contradiction_group", "generate_group", "generate_leveled_group",
]
