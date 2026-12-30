"""Unix timestamp conversion helpers."""

from datetime import datetime, timezone


def unix_to_datetime(timestamp: int | float) -> datetime:
    """Convert a Unix timestamp to a timezone-aware UTC datetime."""
    if isinstance(timestamp, bool) or not isinstance(timestamp, (int, float)):
        raise TypeError("timestamp must be an integer or float")
    return datetime.fromtimestamp(timestamp, tz=timezone.utc)
