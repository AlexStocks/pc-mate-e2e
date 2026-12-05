from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_does_not_shout_by_default():
    assert greet("ada") == "Hello, ada!"


def test_greet_does_not_shout_when_disabled():
    assert greet("ada", shout=False) == "Hello, ada!"


def test_greet_shouts_the_whole_greeting_when_requested():
    assert greet("aDa", shout=True) == "HELLO, ADA!"
