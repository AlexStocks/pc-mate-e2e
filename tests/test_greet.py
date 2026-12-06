import pytest

from greet import greet


def test_greet_salutation_word_defaults_to_hello():
    assert greet("Ada") == "Hello, Ada."


def test_greet_strips_surrounding_whitespace():
    assert greet("  Ada  ") == "Hello, Ada."


def test_greet_salutation_word_is_configurable():
    assert greet("Ada", "Hi") == "Hi, Ada."
    assert greet("Ada", salutation="Hi") == "Hi, Ada."
    assert greet("Ada", "Hi ") == "Hi , Ada."


def test_greet_uses_the_given_punctuation():
    assert greet("Ada", punctuation="!") == "Hello, Ada!"
    assert greet("Ada", punctuation="?") == "Hello, Ada?"


def test_greet_rejects_empty_name():
    with pytest.raises(ValueError):
        greet("")

    with pytest.raises(ValueError):
        greet("   ")
