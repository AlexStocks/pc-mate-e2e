import pytest

from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_uses_the_requested_punctuation():
    assert greet("Ada", punctuation="?") == "Hello, Ada?"


def test_greet_accepts_any_punctuation():
    assert greet("Ada", punctuation=".") == "Hello, Ada."


def test_greet_rejects_an_empty_name():
    with pytest.raises(ValueError, match="empty"):
        greet("")


def test_greet_rejects_a_name_that_is_only_whitespace_before_stripping():
    with pytest.raises(ValueError, match="empty"):
        greet("   ")
