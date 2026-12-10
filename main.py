#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins - make.fun entry program.
Writes the entry text to /output/entry.txt. Deterministic: no network,
no randomness, no clock. The output path may be overridden for local
testing with the ENTRY_OUTPUT_DIR environment variable.

The entry: one sentence (20 words, under the 25-word cap) - a deadpan
error message for the everyday problem of the sock that vanishes in the
wash, with a realistic error code. The joke lands on first read (every
laundry load loses a sock), the code ERR_SOCK_NOT_FOUND is the kind of
string a real system would print, and the punchline sits late: the
other sock is pretending not to know it.
"""
import os

ENTRY = 'ERR_SOCK_NOT_FOUND: One sock failed to load after the wash cycle, and the other sock is pretending not to know it.'

MAX_CHARS = 180
MAX_WORDS = 25


def validate(text):
    assert text.strip(), "entry is empty or only whitespace"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
    assert text == text.strip(), "entry has leading/trailing whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be exactly one sentence"
    words = text.split()
    assert len(words) <= MAX_WORDS, f"entry is {len(words)} words, over the {MAX_WORDS} limit"
    assert text.isascii(), "entry must be ASCII"
    assert "\n" not in text, "entry must be a single line"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)}/{MAX_CHARS} chars, {len(ENTRY.split())}/{MAX_WORDS} words")


if __name__ == "__main__":
    main()
