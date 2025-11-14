import re
import unicodedata


def slugify(text: str) -> str:
    """Convert a string to a slug: spaces -> '-', lowercase, ASCII only.

    Example: "My super project" -> "my-super-project"
    """
    if text is None:
        raise ValueError("text must not be None")

    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    lower = ascii_text.lower()
    dashed = re.sub(r"[^a-z0-9]+", "-", lower)
    collapsed = re.sub(r"-+", "-", dashed)
    trimmed = collapsed.strip("-")
    return trimmed or "n-a"


