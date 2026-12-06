"""A tiny greeting helper used by the pc-mate end-to-end sandbox."""


def greet(name: str, salutation: str = "Hello", punctuation: str = ".") -> str:
    """Return a greeting for ``name``, using ``salutation`` and ``punctuation``."""
    cleaned = name.strip()
    if not cleaned:
        raise ValueError("name must not be empty")
    return f"{salutation}, {cleaned}{punctuation}"
