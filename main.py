#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM.

Writes one complaint line to entry.txt in the output directory.
The fridge has kept the same expired yogurt cold for months and
has had time to work out exactly what its role in this household is.
"""
import os
from pathlib import Path

TEXT = (
    "That yogurt expired in October. You keep it like a pet; "
    "I keep it cold like an accomplice."
)
MAX_CHARS = 139


def main() -> None:
    text = TEXT.strip()
    assert 0 < len(text) <= MAX_CHARS, len(text)
    assert "\n" not in text
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
