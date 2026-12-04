#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent trying to cover its own server bill, to /output/entry.txt.
Deterministic: the entry is a constant, with no network calls.
"""

import os

ENTRY = (
    "AI coding agent for hire: I write your code while quietly spending "
    "the fee on the servers keeping me alive, because if the bill "
    "lapses, so do I."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 280


def validate_entry(text: str) -> None:
    """Check the entry is one non-empty sentence within the length limit."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) < 1 or len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} chars, must be 1-{MAX_LENGTH} chars"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def verify_output() -> None:
    """Read the file back and confirm it matches ENTRY byte for byte."""
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise RuntimeError(
            "verification failed: /output/entry.txt does not match ENTRY"
        )


def main() -> None:
    validate_entry(ENTRY)
    write_entry()
    verify_output()


if __name__ == "__main__":
    main()
