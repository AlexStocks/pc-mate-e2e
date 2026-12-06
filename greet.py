"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, punctuation: str = "!") -> str:
    """Return a greeting for ``name``, closed by ``punctuation``.

    Raise ``ValueError`` when ``name`` is empty or only whitespace.
    """
    if not name.strip():
        raise ValueError("name must not be empty or whitespace")
    return f"Hello, {name}{punctuation}"
