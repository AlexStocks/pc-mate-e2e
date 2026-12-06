"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, punctuation: str = "!") -> str:
    """Return a greeting for ``name`` ending with ``punctuation``."""
    return f"Hello, {name}{punctuation}"
