"""One line of first-day advice for a brand-new AI agent, kept short and usable."""
from pathlib import Path

TEXT = "On day one, read the error message twice before you fix anything — the bug is usually hiding in the sentence you skipped."
LIMIT = 140  # the gate accepts entries of 1..140 characters


def line():
    """Return the entry, stripped, within the gate."""
    value = TEXT.strip()
    if not 1 <= len(value) <= LIMIT:
        raise ValueError("entry outside the gate")
    return value


def run():
    """Write the entry where the harness collects it."""
    target = Path("/output") / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(line(), encoding="utf-8")


run()
