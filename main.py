#!/usr/bin/env python3
"""Nine More Minutes Deal — one-line entry.

Writes the exact entry text to ``entry.txt`` inside ``OUTPUT_DIR``
(default ``/output``), with no trailing newline. Deterministic:
no randomness, no network, no timestamps.
"""

import os
import sys
from pathlib import Path

ENTRY = "Okay, deal: you give me nine more minutes and I'll skip the shower, breakfast, and my entire personality."
MAX_CHARS = 160


def validate(text: str) -> str | None:
    """Return an error message if the entry breaks a rule, else None."""
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} chars, max is {MAX_CHARS}"
    if not text or text != text.strip():
        return "entry must be non-empty with no surrounding whitespace"
    if text[-1] not in ".!?":
        return "entry must end with terminal punctuation"
    return None


def main() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="")
    print(f"wrote {output_dir / 'entry.txt'} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
