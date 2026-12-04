#!/usr/bin/env python3
"""One-sentence office joke for the make.fun office joke-off.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt. Standard library
only, no network, deterministic output.
"""
import os

JOKE = (
    "Our manager calls the weekly status meeting a 'quick sync' because "
    "'a forty-minute hostage situation with slides' wouldn't fit on the "
    "calendar invite."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

# Entry is exactly one sentence, under 200 characters, written to
# $MAKEFUN_OUTPUT_DIR only; nothing is written into the repo directory.
