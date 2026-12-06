from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_uses_custom_punctuation():
    assert greet("Ada", punctuation="?") == "Hello, Ada?"
