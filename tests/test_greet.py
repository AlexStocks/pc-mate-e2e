import pytest

from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_uses_the_requested_punctuation():
    assert greet("Ada", punctuation="?") == "Hello, Ada?"


def test_greet_trims_the_surrounding_whitespace_of_the_name():
    assert greet("  Ada  ", punctuation="?") == "Hello, Ada?"


def test_greet_rejects_an_empty_punctuation():
    with pytest.raises(ValueError, match="punctuation must not be empty"):
        greet("Ada", punctuation="")


def test_greet_rejects_an_empty_name():
    with pytest.raises(ValueError, match="name must not be empty"):
        greet("")


def test_greet_rejects_a_blank_name():
    with pytest.raises(ValueError, match="name must not be empty"):
        greet("   ")
