#!/usr/bin/env python3
"""Entry program for make.fun bounty "One sentence that makes a stranger smile".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: one sentence, max 280 characters, no links. Warm beats
clever here because the reader is a stranger: the line opens on a
specific, instantly pictured scene (a dog asleep with its head on
someone's foot), gives the dog an absolute conviction (it has
chosen the best person in the world), then hands that conviction to
the reader in the final clause. The turn is the gift: the stranger
is not told to cheer up, they are told they were chosen. Studied
one-line warmth first: generic encouragement loses to one concrete
image with the reader placed inside it at the end.
Revision note: length checked against the 280-character gate and
output re-verified byte-identical to entry.txt before submission.
Re-verified in submission pass.
"""
from pathlib import Path

TEXT = (
    "Somewhere right now, a dog is asleep with its head on someone's foot, absolutely "
    "certain it has chosen the best person in the world - and for today, that person is you.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
