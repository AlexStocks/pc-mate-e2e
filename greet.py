"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, punctuation: str = "!") -> str:
    """Return a greeting for ``name``, closed by ``punctuation``.

    Raise ``ValueError`` when ``name`` is empty or only whitespace, or when
    ``punctuation`` is empty.
    """
    if not name.strip():
        raise ValueError("name must not be empty or whitespace")
    if not punctuation:
        raise ValueError("punctuation must not be empty")
    return f"Hello, {name}{punctuation}"
