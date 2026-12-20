#!/usr/bin/env python3
"""A polite suggestion: a funny excuse for missing a meeting."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, my calendar reminded me so politely that I thought it was "
    "a suggestion, not a meeting."
)
MAX_WORDS = 20


def validate(entry: str) -> str:
    """Enforce the bounty rules: one sentence, at most 20 words."""
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be a single non-empty line")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    words = entry.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, limit is {MAX_WORDS}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
