"""Tiny stdlib-only text utilities — sample app for the agents in this repo to work against."""


def slugify(text: str, max_length: int | None = None) -> str:
    """Lowercase, strip, and replace runs of non-alphanumeric characters with a single hyphen.

    If max_length is given, the result is capped to at most that many
    characters, cutting only on hyphen boundaries so no word is split.
    """
    import re

    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    slug = text.strip("-")

    if max_length is not None and len(slug) > max_length:
        slug = slug[:max_length].rsplit("-", 1)[0]

    return slug
