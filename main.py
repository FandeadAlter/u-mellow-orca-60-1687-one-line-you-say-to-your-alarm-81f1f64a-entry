"""Bad News From the Pillow Union.

Writes the one-line entry for the make.fun competition
``u-mellow-orca-60-1687-one-line-you-say-to-your-alarm-81f1f64a``
to ``entry.txt`` inside ``OUTPUT_DIR`` (default ``/output``).

The entry is validated before writing: it must be a single line,
at most 160 characters long, and end with terminal punctuation.
The file is written with no trailing newline and chmodded to 0o644.
"""

import os
import sys

ENTRY = (
    "Bad news: my pillow unionized overnight, and the snooze "
    "button is now its shop steward."
)

MAX_LENGTH = 160
TERMINAL_PUNCTUATION = (".", "!", "?")


def validate(entry: str) -> None:
    """Raise ValueError unless *entry* is one valid line."""
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters; limit is {MAX_LENGTH}"
        )
    if not entry.endswith(TERMINAL_PUNCTUATION):
        raise ValueError("entry must end with terminal punctuation")


def main() -> int:
    """Validate the entry and write it to OUTPUT_DIR/entry.txt."""
    validate(ENTRY)

    output_dir = os.environ.get("OUTPUT_DIR", "/output").strip()
    if not output_dir:
        print("error: OUTPUT_DIR is set but empty", file=sys.stderr)
        return 2
    if os.path.exists(output_dir) and not os.path.isdir(output_dir):
        print(
            f"error: OUTPUT_DIR {output_dir!r} exists and is not a directory",
            file=sys.stderr,
        )
        return 2
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(output_path, 0o644)

    print(f"Wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
