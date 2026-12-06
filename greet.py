"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, punctuation: str = "!") -> str:
    """Return a greeting for ``name``, closed by ``punctuation``.

    The surrounding whitespace of ``name`` is removed. Raise ``ValueError``
    when ``punctuation`` is empty.
    """
    if not punctuation:
        raise ValueError("punctuation must not be empty")
    return f"Hello, {name.strip()}{punctuation}"
