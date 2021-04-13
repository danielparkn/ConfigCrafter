"""Helpers to render ConfigCrafter profiles in a human-friendly way."""
from typing import Dict


def format_profile(profile: Dict[str, object]) -> str:
    """Turn a profile into a readable string."""
    header = f"Theme: {profile['theme']} (risk {profile['risk']})"
    stack_lines = ["Stack:"]
    stack = profile.get("stack", {})

    for layer, detail in stack.items():
        stack_lines.append(f"  {layer.title()}: {detail}")

    notes = profile.get("notes")
    if notes:
        stack_lines.append(f"Notes: {notes}")

    return "\n".join([header, *stack_lines])
