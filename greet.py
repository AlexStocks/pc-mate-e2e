"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, farewell: str = "") -> str:
    """Return a greeting for ``name`` followed by an optional ``farewell``.

    Raise ``ValueError`` when ``name`` is empty.
    """
    if not name:
        raise ValueError("name must not be empty")
    greeting = f"Hello, {name}!"
    if farewell:
        greeting = f"{greeting} {farewell}"
    return greeting
