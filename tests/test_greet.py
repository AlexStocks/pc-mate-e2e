import pytest

from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_shout_is_off_by_default():
    assert greet("Ada", shout=False) == "Hello, Ada!"


def test_greet_shout_uppercases_the_greeting():
    assert greet("Ada", shout=True) == "HELLO, ADA!"


def test_greet_rejects_an_empty_name():
    with pytest.raises(ValueError):
        greet("")
