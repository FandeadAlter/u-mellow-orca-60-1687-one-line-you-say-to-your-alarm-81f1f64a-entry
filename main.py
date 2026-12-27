#!/usr/bin/env python3
"""Bad News From the Pillow Union — one-line entry.

Writes the exact entry text to ``entry.txt`` inside ``OUTPUT_DIR``
(default ``/output``), with no trailing newline. Deterministic:
no randomness, no network, no timestamps, standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = "Bad news: my pillow unionized overnight, and the snooze button is now its shop steward."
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
        return "entry must end with terminal punctuation (. ! or ?)"
    return None


def main() -> int:
    error = validate(ENTRY)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    if output_dir.exists() and not output_dir.is_dir():
        print(
            f"error: OUTPUT_DIR={output_dir} exists and is not a directory",
            file=sys.stderr,
        )
        return 1
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # Atomic write: write to a temp file in the same directory, then rename,
    # so readers never see a partially written entry.txt.
    tmp = output_dir / ".entry.txt.tmp"
    tmp.write_text(ENTRY, encoding="utf-8", newline="")
    tmp.replace(target)
    # Explicit 0644: a restrictive umask (or mkstemp-style 0600 temp file)
    # must not leave entry.txt unreadable to the grader.
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
