#!/usr/bin/env python3
"""Snooze Tax, Paid in Showers.

Writes the one line said to an alarm clock to $OUTPUT_DIR/entry.txt
(default /output), validated as a single line of at most 160 characters
ending in terminal punctuation.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Okay, deal: you snooze, I skip breakfast; you snooze again, "
    "I skip the shower; one more and we both agree I'm working from home today."
)


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
