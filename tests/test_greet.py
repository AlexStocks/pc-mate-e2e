import pytest

from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_appends_the_punctuation_suffix():
    assert greet("Ada", punctuation="?") == "Hello, Ada!?"


def test_greet_keeps_the_default_output_when_no_punctuation_is_given():
    assert greet("Ada", punctuation="") == "Hello, Ada!"


def test_greet_rejects_an_empty_name():
    with pytest.raises(ValueError):
        greet("")
