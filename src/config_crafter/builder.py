"""Configuration profile builder for ConfigCrafter."""
from random import Random
from typing import Dict, List, Optional

from .templates import STACK_LIBRARY


def _pick_from_palette(palette: Random, choices: List[str]) -> str:
    """Helper for selecting a single element from template lists."""
    return palette.choice(choices)


def craft_profile(
    theme: str,
    risk: str,
    notes: str = "",
    seed: Optional[int] = None,
) -> Dict[str, object]:
    """Build a random configuration snapshot for a given theme."""

    palette = Random(seed)
    theme_data = STACK_LIBRARY.get(theme, STACK_LIBRARY["web2"])

    stack = {
        category: _pick_from_palette(palette, theme_data[category])
        for category in ("runtime", "storage", "deployment", "observability")
    }

    return {
        "theme": theme,
        "risk": risk,
        "stack": stack,
        "notes": notes,
    }
