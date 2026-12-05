import pytest

from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_adds_the_requested_farewell():
    assert greet("Ada", farewell="Bye") == "Hello, Ada! Bye"


def test_greet_keeps_the_default_farewell_when_it_is_empty():
    assert greet("Ada", farewell="") == "Hello, Ada!"


def test_greet_rejects_an_empty_name():
    with pytest.raises(ValueError, match="empty"):
        greet("")
