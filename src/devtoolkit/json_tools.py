"""Helpers for validating and formatting JSON."""

import json
from typing import Any


def validate_json(value: str) -> bool:
    """Return True if *value* is valid JSON, otherwise False."""
    try:
        json.loads(value)
    except (json.JSONDecodeError, TypeError):
        return False
    return True


def pretty_json(value: str, *, indent: int = 2, sort_keys: bool = True) -> str:
    """Parse JSON text and return consistently formatted JSON.

    Raises:
        json.JSONDecodeError: If *value* is not valid JSON.
        ValueError: If *indent* is negative.
    """
    if indent < 0:
        raise ValueError("indent must be zero or greater")
    parsed: Any = json.loads(value)
    return json.dumps(parsed, indent=indent, sort_keys=sort_keys, ensure_ascii=False)
