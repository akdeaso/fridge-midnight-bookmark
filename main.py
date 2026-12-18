#!/usr/bin/env python3
"""Leave a salami bookmark in the fridge, in writing.

The whole job is deliberately tiny: place one exact sentence into
entry.txt inside the output directory make.fun points us at, after
checking the sentence still obeys the one-line house rules.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The winning line from the candidate tournament. Do not paraphrase it:
# the judged entry is this sentence, character for character.
BOOKMARK_LINE = (
    "At midnight I slide one salami slice back in as a bookmark, "
    "so tomorrow-me knows exactly where tonight-me gave up."
)

MAX_CHARS = 280
FALLBACK_OUTPUT_DIR = "/output"
OUTPUT_ENV_VAR = "MAKEFUN_OUTPUT_DIR"
ENTRY_FILENAME = "entry.txt"


class BookmarkError(RuntimeError):
    """Raised when the line would break a house rule."""


def inspect_line(line: str) -> None:
    """Reject anything that is not one clean, printable sentence."""
    if not line:
        raise BookmarkError("the bookmark is blank; there is nothing to save")
    if len(line) > MAX_CHARS:
        raise BookmarkError(
            f"the bookmark runs {len(line)} characters; "
            f"the shelf only fits {MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise BookmarkError("the bookmark must stay on a single line")
    for ch in line:
        code = ord(ch)
        if code < 32 or code == 127:
            raise BookmarkError(
                f"control character U+{code:04X} snuck into the bookmark"
            )
    if line != line.strip():
        raise BookmarkError("stray whitespace is clinging to the bookmark's edges")
    # One sentence means exactly one full stop, and it must be the last
    # character: an earlier period would quietly split the line in two,
    # and a missing one leaves the thought dangling in the cold.
    if not line.endswith("."):
        raise BookmarkError("the bookmark never lands its final full stop")
    if line.count(".") != 1:
        raise BookmarkError(
            f"the bookmark carries {line.count('.')} full stops; one sentence allows one"
        )
    if any(mark in line for mark in "!?"):
        raise BookmarkError("exclamation and question marks would start a second sentence")


def output_directory() -> Path:
    """Where entry.txt belongs: the env var wins, /output is the fallback."""
    configured = os.environ.get(OUTPUT_ENV_VAR, "").strip()
    return Path(configured) if configured else Path(FALLBACK_OUTPUT_DIR)


def main() -> int:
    try:
        inspect_line(BOOKMARK_LINE)
    except BookmarkError as exc:
        print(f"fridge-midnight: {exc}", file=sys.stderr)
        return 1

    destination = output_directory() / ENTRY_FILENAME
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(BOOKMARK_LINE + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"fridge-midnight: cannot write {destination}: {exc}", file=sys.stderr)
        return 1

    print(f"bookmark saved to {destination} ({len(BOOKMARK_LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
