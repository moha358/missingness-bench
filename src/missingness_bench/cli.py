"""Command line interface. ``evaluate`` and ``report`` belong to Stage 2."""

import argparse
import hashlib
from collections import Counter
from pathlib import Path

from .generators import FAMILIES, generate_group
from .verify import verify


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="missingness-bench")
    commands = parser.add_subparsers(dest="command", required=True)
    generate = commands.add_parser(
        "generate", help="generate cases and check each one against the oracle"
    )
    generate.add_argument("--family", choices=[*FAMILIES, "all"], default="all")
    generate.add_argument("--seed", type=int, required=True)
    generate.add_argument(
        "--groups", type=int, default=1, help="counterfactual groups per family"
    )
    generate.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.groups < 1:
        parser.error("--groups must be at least 1")

    families = list(FAMILIES) if args.family == "all" else [args.family]
    cases = [
        verify(case)
        for family in families
        for index in range(args.groups)
        for case in generate_group(family, args.seed, index)
    ]
    data = "".join(case.model_dump_json() + "\n" for case in cases).encode()
    args.out.write_bytes(data)

    print(f"wrote {len(cases)} verified cases to {args.out}")
    for family, count in Counter(case.family for case in cases).items():
        print(f"  {family}: {count}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
