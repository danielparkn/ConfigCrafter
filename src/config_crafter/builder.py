"""Minimal builder scaffold for ConfigCrafter."""
from typing import Dict


def craft_profile(theme: str, risk: str, notes: str) -> Dict[str, str]:
    """Return a placeholder profile until the templates arrive."""
    return {"theme": theme, "risk": risk, "notes": notes}
