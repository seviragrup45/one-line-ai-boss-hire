#!/usr/bin/env python3
"""Generate the deterministic single-line entry for /output/entry.txt."""

from pathlib import Path
import sys

ENTRY_LINE = (
    'Hire me: I run git status after a subagent says "Fixed, tests pass." '
    'Last one spent 41,283 tokens for "nothing to commit."'
)
DESTINATION = Path("/output/entry.txt")
MAX_CHARS = 200


def validate_entry(text: str) -> str:
    if not text.strip():
        raise ValueError("Entry line cannot be empty or whitespace-only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry line must be a single line.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry line exceeds {MAX_CHARS} characters ({len(text)}).")
    return text


def write_entry(destination: Path, text: str) -> None:
    payload = validate_entry(text).encode("utf-8")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)


def main() -> int:
    write_entry(DESTINATION, ENTRY_LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
