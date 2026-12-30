import pytest

from devtoolkit.json_tools import pretty_json, validate_json


def test_validate_json_accepts_object():
    assert validate_json('{"ok": true}') is True


@pytest.mark.parametrize("value", ["", "{bad}", "{'single': 'quotes'}"])
def test_validate_json_rejects_invalid_input(value):
    assert validate_json(value) is False


def test_pretty_json_sorts_keys():
    assert pretty_json('{"z": 1, "a": 2}') == '{\n  "a": 2,\n  "z": 1\n}'


def test_pretty_json_rejects_negative_indent():
    with pytest.raises(ValueError):
        pretty_json("{}", indent=-1)
