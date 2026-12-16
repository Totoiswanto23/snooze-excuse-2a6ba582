"""The Funniest One-Line Excuse for Hitting Snooze — entry (115 characters, limit 120)."""

import os
from pathlib import Path

ENTRY = 'My bed just offered nine more minutes with no meetings, no pants, and no consequences. It would be rude to decline.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
