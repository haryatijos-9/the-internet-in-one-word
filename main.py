#!/usr/bin/env python3
"""The Internet in One Word — @haryatijos-9.

One word for the whole internet: brainrot.
The internet is a machine that turns attention into brainrot,
and brainrot is what the whole internet runs on.
"""

import os

WORD = "brainrot"


def validate(word: str) -> str:
    """The gate: UTF-8 text, 1-30 chars, not only whitespace, one word."""
    cleaned = word.strip()
    assert cleaned, "word must not be empty"
    assert 1 <= len(cleaned) <= 30, "word must be 1-30 characters"
    assert len(cleaned.split()) == 1, "entry must be a single word"
    return cleaned


def main() -> None:
    word = validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
