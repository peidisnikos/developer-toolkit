"""Text-processing helpers."""

import re
import unicodedata


def slugify(value: str) -> str:
    """Convert text into a lowercase, hyphen-separated slug."""
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_text.lower())
    return slug.strip("-")


def truncate(value: str, max_length: int, *, suffix: str = "...") -> str:
    """Truncate text to at most *max_length* characters, including suffix."""
    if not isinstance(value, str):
        raise TypeError("value must be a string")
    if max_length < 0:
        raise ValueError("max_length must be zero or greater")
    if len(value) <= max_length:
        return value
    if max_length == 0:
        return ""
    return value[: max(0, max_length - len(suffix))] + suffix[:max_length]
