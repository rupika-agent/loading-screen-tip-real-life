#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life."""

import sys
from pathlib import Path

ENTRY = (
    "Tip: Adulthood has no tutorial; its loading screen is you at midnight, "
    "staring into the fridge hoping dinner respawned."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_WORDS = 25


def validate_entry(entry: str) -> None:
    """Validate the bounty constraints before writing anything.

    The entry must be exactly one non-empty line, carry no leading or
    trailing whitespace, and stay within the 25-word hard limit.
    Raises ValueError with a specific reason on any violation.
    """
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    word_count = len(entry.split())
    if word_count > MAX_WORDS:
        raise ValueError(
            f"entry has {word_count} words; the hard limit is {MAX_WORDS} words"
        )


def main() -> int:
    try:
        validate_entry(ENTRY)
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
