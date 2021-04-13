"""Command line glue for ConfigCrafter."""
import argparse
from typing import Optional, Sequence

from .builder import craft_profile
from .formatter import format_profile

THEMES = ["web2", "web3", "ai", "trading", "tooling"]
RISK_LEVELS = ["low", "medium", "high"]


def parse_args(argv: Optional[Sequence[str]] = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Draft configuration fragments.")
    parser.add_argument("--theme", choices=THEMES, default="web2", help="The theme for the draft.")
    parser.add_argument("--risk", choices=RISK_LEVELS, default="medium", help="Comfort zone for the config.")
    parser.add_argument("--notes", default="", help="Extra context to keep in mind.")
    parser.add_argument("--count", type=int, default=1, help="How many variants to emit.")
    parser.add_argument("--seed", type=int, default=None, help="Fix the seed for repeatable drafts.")
    return parser.parse_args(argv)


def run(argv: Optional[Sequence[str]] = None) -> None:
    args = parse_args(argv)
    for _index in range(args.count):
        profile = craft_profile(args.theme, args.risk, args.notes, seed=args.seed)
        print(format_profile(profile))
        print(\"-\" * 40)
