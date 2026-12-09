#!/usr/bin/env python3
"""Describe Your Cat in One Line - make.fun bounty entry.

The program writes one line describing a cat to /output/entry.txt:
at most 200 characters, specific enough that no other cat could wear
it. The line is a constant in this file: no input is read, no
network is used, and every run writes the same text, byte for byte.

The cat: an orange tabby holding a 4 a.m. meeting on its owner's
chest, billing in knocked-over water glasses.
"""

import os

TEXT = (
    "My orange tabby holds a 4am meeting on my chest every night, "
    "then bills me in knocked-over water glasses."
)


def main():
    # Gate: one line, 1-200 characters.
    assert 1 <= len(TEXT) <= 200, "line must be 1-200 characters"
    assert TEXT.count(".") == 1 and TEXT.endswith("."), "line must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
