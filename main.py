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


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
