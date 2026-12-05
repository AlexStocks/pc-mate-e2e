from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"
