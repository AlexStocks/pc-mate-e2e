"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, punctuation: str = "") -> str:
    """Return a greeting for ``name`` with ``punctuation`` appended as a suffix.

    Raise ``ValueError`` when ``name`` is empty.
    """
    if not name:
        raise ValueError("name must not be empty")
    return f"Hello, {name}!{punctuation}"
