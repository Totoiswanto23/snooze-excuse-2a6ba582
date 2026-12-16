"""Snooze excuse: one line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "My bed just offered nine more minutes with no meetings, no pants, "
    "and no consequences. It would be rude to decline."
)


def emit() -> None:
    # Nine more minutes; the gate is 120 characters, one line.
    assert "\n" not in LINE and len(LINE) <= 120
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
