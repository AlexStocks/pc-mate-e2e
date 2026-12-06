"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, greeting: str = "") -> str:
    """Return ``greeting`` followed by a greeting for ``name``.

    The prefix is placed verbatim in front of the greeting, so any spacing
    belongs to the caller.

    Raise ``ValueError`` when ``name`` is empty.
    """
    if not name:
        raise ValueError("name must not be empty")
    return f"{greeting}Hello, {name}!"
