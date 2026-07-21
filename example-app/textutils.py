"""Tiny stdlib-only text utilities — sample app for the agents in this repo to work against."""


def slugify(text: str) -> str:
    """Lowercase, strip, and replace runs of non-alphanumeric characters with a single hyphen."""
    import re

    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")
