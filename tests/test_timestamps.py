from datetime import datetime, timezone

import pytest

from devtoolkit.timestamps import unix_to_datetime


def test_unix_to_datetime_returns_utc_datetime():
    assert unix_to_datetime(0) == datetime(1970, 1, 1, tzinfo=timezone.utc)


def test_unix_to_datetime_supports_fractional_seconds():
    result = unix_to_datetime(1.5)
    assert result.microsecond == 500000


@pytest.mark.parametrize("value", [True, "123", None])
def test_unix_to_datetime_rejects_non_numeric_values(value):
    with pytest.raises(TypeError):
        unix_to_datetime(value)
