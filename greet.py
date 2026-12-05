"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, punctuation: str = "!", prefix: str = "Hello") -> str:
    """Return a greeting for ``name`` that starts with ``prefix`` and ends with ``punctuation``.

    Raise ``ValueError`` when ``name`` is empty.
    """
    if not name:
        raise ValueError("name must not be empty")
    return f"{prefix}, {name}{punctuation}"
