import pytest

from devtoolkit.json_tools import json_equal, pretty_json, validate_json


def test_validate_json_accepts_object():
    assert validate_json('{"ok": true}') is True


@pytest.mark.parametrize("value", ["", "{bad}", "{'single': 'quotes'}", "NaN"])
def test_validate_json_rejects_invalid_input(value):
    assert validate_json(value) is False


def test_pretty_json_sorts_keys():
    assert pretty_json('{"z": 1, "a": 2}') == '{\n  "a": 2,\n  "z": 1\n}'


def test_pretty_json_rejects_negative_indent():
    with pytest.raises(ValueError):
        pretty_json("{}", indent=-1)


def test_json_equal_ignores_object_key_order_and_whitespace():
    assert json_equal('{"a":1,"b":2}', '{ "b": 2, "a": 1 }') is True


def test_json_equal_preserves_array_order():
    assert json_equal("[1, 2]", "[2, 1]") is False
