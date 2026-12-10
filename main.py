#!/usr/bin/env python3
"""One-Sentence Dev Horror Story -- make.fun program/v1 entry.

Writes a single-sentence developer horror story (200 characters or fewer)
to /output/entry.txt, the path the grader reads.

The story names a real developer nightmare -- a Friday-afternoon deploy
straight to production -- and lands the scare with a chilling payoff: the
database is gone, and the backup everyone trusted had already been failing
silently for six months. One sentence, one scare, no setup wasted.
"""

from __future__ import annotations

import os
import re
import sys

STORY = (
    "On Friday at 5pm he deployed to production, the database vanished, "
    "and the backup he had trusted for years had been failing silently for "
    "six months."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 200


def is_one_sentence(text: str) -> bool:
    """True when the text is exactly one sentence: a single sentence-ending
    mark, sitting at the very end, and nothing else that could read as a
    second sentence."""
    stripped = text.strip()
    if not stripped:
        return False
    terminators = re.findall(r"[.!?]", stripped)
    return len(terminators) == 1 and stripped[-1] in ".!?"


def validate(text: str) -> None:
    """Enforce the competition's gate before anything is written: UTF-8 text
    of 1 to 200 characters, not only white space, in exactly one sentence."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"story must be 1-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise SystemExit("story must not have leading or trailing whitespace")
    if not is_one_sentence(text):
        raise SystemExit("story must be exactly one sentence")


def main() -> int:
    story = STORY
    validate(story)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(story)
    print(f"wrote {len(story)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
