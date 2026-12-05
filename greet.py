"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, shout: bool = False, punctuation: str = "!", prefix: str = "Hello") -> str:
    """Return a greeting for ``name``, in upper case when ``shout`` is true.

    The greeting starts with ``prefix`` (default ``"Hello"``) and ends with
    ``punctuation`` (default ``"!"``).
    """
    greeting = f"{prefix}, {name}{punctuation}"
    return greeting.upper() if shout else greeting
