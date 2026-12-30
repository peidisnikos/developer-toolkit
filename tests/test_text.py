import pytest

from devtoolkit.text import slugify, truncate


def test_slugify_basic_text():
    assert slugify("Hello, Developer World!") == "hello-developer-world"


def test_slugify_normalizes_accents():
    assert slugify("Crème brûlée") == "creme-brulee"


def test_slugify_empty_punctuation():
    assert slugify("!!!") == ""


def test_slugify_requires_string():
    with pytest.raises(TypeError):
        slugify(42)


def test_truncate_keeps_short_text():
    assert truncate("short", 10) == "short"


def test_truncate_respects_total_length():
    assert truncate("a long sentence", 8) == "a lon..."


def test_truncate_zero_length():
    assert truncate("anything", 0) == ""
