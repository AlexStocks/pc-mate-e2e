import pytest

from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_uses_the_requested_punctuation():
    assert greet("Ada", punctuation="?") == "Hello, Ada?"


def test_greet_keeps_the_default_punctuation_when_none_is_given():
    assert greet("Ada", punctuation="!") == "Hello, Ada!"


def test_greet_accepts_any_punctuation():
    assert greet("Ada", punctuation=".") == "Hello, Ada."


def test_greet_uses_the_requested_prefix():
    assert greet("Ada", prefix="Hi") == "Hi, Ada!"


def test_greet_keeps_the_default_prefix_when_none_is_given():
    assert greet("Ada", prefix="Hello") == "Hello, Ada!"


def test_greet_combines_a_custom_prefix_and_punctuation():
    assert greet("Ada", prefix="Hi", punctuation="?") == "Hi, Ada?"


def test_greet_rejects_an_empty_name():
    with pytest.raises(ValueError, match="empty"):
        greet("")
