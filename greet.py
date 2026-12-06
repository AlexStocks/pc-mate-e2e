"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, shout: bool = False) -> str:
    """Return a greeting for ``name``, uppercased when ``shout`` is true."""
    if not name:
        raise ValueError("name must not be empty")
    greeting = f"Hello, {name}!"
    return greeting.upper() if shout else greeting
