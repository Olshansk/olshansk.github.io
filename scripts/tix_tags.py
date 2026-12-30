"""Shared action vocabulary for new captures and draft migration."""

import json
import re
from pathlib import Path


def unique_keys(pairs):
    """Reject duplicate JSON keys before the decoder can discard an action."""
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate key in data/tix.json")
    return result


def validate_registry(registry: dict) -> dict[str, str]:
    """Require distinct tag URLs, including after Hugo lowercases the terms."""
    actions = registry["actions"]
    seen = {"tix"}
    for code, name in actions.items():
        for term, pattern in ((code, r"TI[A-Z][a-z]*"), (name, r"TodayI[A-Z][A-Za-z]*")):
            if not re.fullmatch(pattern, term) or term.lower() in seen:
                raise ValueError(f"Invalid or conflicting TIX term: {term}")
            seen.add(term.lower())
    if registry["pinned"] != ["TIX", "TIQ", "TIB", "TIT"] or not set(registry["pinned"][1:]) <= actions.keys():
        raise ValueError("Expected the four pinned filters TIX, TIQ, TIB and TIT")
    return actions


REGISTRY = Path(__file__).resolve().parents[1] / "data/tix.json"
ACTIONS = validate_registry(json.loads(REGISTRY.read_text(), object_pairs_hook=unique_keys))


def tags_for(code: str) -> list[str]:
    """Return the complete ordered classification for a registered code."""
    if code not in ACTIONS:
        raise ValueError(f"Expected ACTION from data/tix.json ({', '.join(ACTIONS)})")
    return ["TIX", code, ACTIONS[code]]
