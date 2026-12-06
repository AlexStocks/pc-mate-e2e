import pytest

from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_adds_the_requested_greeting_prefix():
    assert greet("Ada", greeting="Hi ") == "Hi Hello, Ada!"


def test_greet_keeps_the_default_greeting_prefix_when_it_is_empty():
    assert greet("Ada", greeting="") == "Hello, Ada!"


def test_greet_places_the_greeting_prefix_verbatim_in_front():
    assert greet("Ada", greeting="Hi") == "HiHello, Ada!"


def test_greet_rejects_an_empty_name():
    with pytest.raises(ValueError, match="name must not be empty"):
        greet("")
