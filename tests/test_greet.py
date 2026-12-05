from greet import greet


def test_greet_returns_a_greeting():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_does_not_shout_by_default():
    assert greet("ada") == "Hello, ada!"


def test_greet_does_not_shout_when_disabled():
    assert greet("ada", shout=False) == "Hello, ada!"


def test_greet_shouts_the_whole_greeting_when_requested():
    assert greet("aDa", shout=True) == "HELLO, ADA!"


def test_greet_accepts_an_explicit_exclamation_mark():
    assert greet("Ada", punctuation="!") == "Hello, Ada!"


def test_greet_uses_the_requested_punctuation():
    assert greet("Ada", punctuation="?") == "Hello, Ada?"


def test_greet_keeps_the_name_case_with_a_custom_punctuation():
    assert greet("aDa", punctuation=".") == "Hello, aDa."


def test_greet_shouts_the_whole_greeting_with_a_custom_punctuation():
    assert greet("aDa", shout=True, punctuation="?") == "HELLO, ADA?"


def test_greet_uses_the_default_prefix():
    assert greet("Ada", prefix="Hello") == "Hello, Ada!"


def test_greet_uses_the_requested_prefix():
    assert greet("Ada", prefix="Hi") == "Hi, Ada!"


def test_greet_keeps_the_name_case_with_a_custom_prefix():
    assert greet("aDa", prefix="hi") == "hi, aDa!"


def test_greet_combines_a_custom_prefix_and_punctuation():
    assert greet("Ada", prefix="Hi", punctuation="?") == "Hi, Ada?"


def test_greet_shouts_the_whole_greeting_with_a_custom_prefix():
    assert greet("aDa", prefix="Hi", shout=True) == "HI, ADA!"
