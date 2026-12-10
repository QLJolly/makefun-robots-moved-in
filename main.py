#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest.

Writes one single-line joke about robots quietly taking over
everyday life to /output/entry.txt.

Gate (from the contest rules): /output/entry.txt must be UTF-8 text
of 1 to 240 characters, not only white space, on a single line.
Only a valid entry goes before the judge.
"""

import os

JOKE = "My robot vacuum reversed over the dog's tail, apologised, and now they take turns napping in the sunbeam while the floor stays filthy."

MAX_CHARS = 240


def validate(text):
    """Enforce the contest gate: non-blank, one line, 1-240 chars."""
    if not text.strip():
        raise ValueError("joke must not be blank")
    if "\n" in text:
        raise ValueError("joke must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke is {len(text)} chars, over the {MAX_CHARS} limit")
    return text


def main():
    joke = validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke + "\n")
    print(joke)


if __name__ == "__main__":
    main()
