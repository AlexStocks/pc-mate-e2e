"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, shout: bool = False, punctuation: str = "!") -> str:
    """Return a greeting for ``name``, in upper case when ``shout`` is true.

    The greeting ends with ``punctuation``, which defaults to ``"!"``.
    """
    greeting = f"Hello, {name}{punctuation}"
    return greeting.upper() if shout else greeting
