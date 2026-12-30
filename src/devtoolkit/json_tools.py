"""Helpers for validating, comparing and formatting JSON."""

import json
from typing import Any


def _reject_constant(value: str) -> None:
    raise ValueError(f"{value} is not valid standard JSON")


def validate_json(value: str) -> bool:
    """Return True if *value* is valid standard JSON, otherwise False."""
    try:
        json.loads(value, parse_constant=_reject_constant)
    except (json.JSONDecodeError, TypeError, ValueError):
        return False
    return True


def pretty_json(value: str, *, indent: int = 2, sort_keys: bool = True) -> str:
    """Parse JSON text and return consistently formatted JSON."""
    if indent < 0:
        raise ValueError("indent must be zero or greater")
    parsed: Any = json.loads(value, parse_constant=_reject_constant)
    return json.dumps(parsed, indent=indent, sort_keys=sort_keys, ensure_ascii=False)


def json_equal(first: str, second: str) -> bool:
    """Return whether two JSON documents represent equal data structures.

    Object key order and insignificant whitespace are ignored. Array order and
    value types are preserved. Invalid JSON raises a JSON parsing error.
    """
    left = json.loads(first, parse_constant=_reject_constant)
    right = json.loads(second, parse_constant=_reject_constant)
    return left == right
