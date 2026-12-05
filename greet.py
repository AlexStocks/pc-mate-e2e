"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, shout: bool = False) -> str:
    """Return a greeting for ``name``, in upper case when ``shout`` is true."""
    greeting = f"Hello, {name}!"
    return greeting.upper() if shout else greeting
