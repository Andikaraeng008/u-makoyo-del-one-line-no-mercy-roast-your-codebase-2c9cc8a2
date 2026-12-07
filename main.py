"""Roast Your Codebase entry: emit Sappo's chosen one-liner (102/180)."""

from pathlib import Path

ROAST = (
    "Your codebase has a 'temporary' fix old enough to vote, "
    "and every release is just negotiating with it."
)


def emit() -> None:
    assert 1 <= len(ROAST) <= 180
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ROAST, encoding="utf-8", newline="")


emit()
