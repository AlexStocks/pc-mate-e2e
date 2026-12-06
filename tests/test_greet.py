import pytest

from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_accepts_custom_punctuation():
    assert greet("Ada", punctuation="?") == "Hello, Ada?"


def test_greet_rejects_an_empty_name():
    with pytest.raises(ValueError):
        greet("")
