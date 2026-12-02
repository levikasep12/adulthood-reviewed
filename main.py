#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- make.fun entry.

Writes one plain-text sentence, a product review of being an
adult, to /output/entry.txt (the path the program/v1 harness
gates on: UTF-8 text of 1 to 160 characters; the judge brief
also caps the sentence at 25 words).

The line is a fixed, hand-written sentence: deterministic by
construction, so two runs write the same bytes. Standard library
only, no network, no environment reads, and no dependence on the
working directory -- every path is resolved from this file's own
directory, except /output, which is the harness-provided mount.
"""

import os
from pathlib import Path

# Revised after the first draft above: the sentence now opens
# with the buyer's verdict the brief asks for, names two
# specific adult truths every reader recognises -- the nightly
# dinner decision and the bills -- and lands its joke by
# treating the bills as downloadable content nobody ordered.
# One sentence, 19 words, nothing padded.
LINE = (
    "Would not recommend: adulthood is deciding what to eat until "
    "you die, and the bills arrive as downloadable content."
)

MAX_CHARS = 160
MAX_WORDS = 25


def output_path() -> Path:
    """Where the judged text goes.

    The harness mounts /output for the entry's program. Locally,
    where that mount does not exist, write beside this script
    instead so the program can still be run and verified by hand.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    text = LINE
    if not text.strip():
        raise SystemExit("entry line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(text)} chars, cap is {MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise SystemExit(f"entry line is {len(text.split())} words, cap is {MAX_WORDS}")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} chars, {len(text.split())} words -> {path})")


if __name__ == "__main__":
    main()
