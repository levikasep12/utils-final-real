#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase -- entry.

The bounty wants one brutally honest line, at most 180
characters, roasting a messy codebase or side project.
The judge brief is strict about what wins: the roast
must be built on a specific mess a developer would
recognize, it must land its joke on a first read, and
it must name a real flaw instead of a vague insult.
Every word has to work, in one line, with no second
sentence to hide behind.

This program writes its line to /output/entry.txt, the
path the program/v1 harness reads, after auditing it:
a single non-empty line inside the 180-character cap
and a single sentence. The line is a fixed literal, so
every run writes identical bytes. Standard library
only, no network, and the local fallback path resolves
from this file's own directory, never from the working
directory the program happens to be started in.
"""

import os
from pathlib import Path

# First draft: name the mess plainly -- one giant utils
# file that does everything and that nobody dares to
# touch. It has the specific flaw (a 4,000-line utils
# module holding the payments) and a real sting (the
# only test is a screenshot), but it reads like a bug
# report: the numbers arrive before the joke does, and
# "the only test is a screenshot of it working once"
# trails off instead of snapping shut.
#
# Revision: give the file the name it actually has on
# every 2am disk -- utils_final_REAL.py -- because that
# filename is the confession before the sentence even
# starts. Drop the line-count statistic, keep the two
# damning facts in rising order (it imports itself, it
# runs the payments), and promote the screenshot from a
# trailing clause to the noun the sentence lands on:
# the test suite IS a screenshot. One sentence, and the
# last five words are the whole maintenance policy.
LINE = (
    "Our whole app lives in utils_final_REAL.py, which "
    "imports itself, runs the payments, and nobody "
    "edits it because the test suite is a screenshot "
    "of it working once."
)

MAX_CHARS = 180


def output_path() -> Path:
    """Return where the judged text must be written.

    Under the harness, /output is mounted and writable.
    Run by hand there is no such mount, so the text goes
    to an output folder beside this script instead.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_line(text: str) -> None:
    """Refuse any text the gate or the brief would refuse."""
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, cap is {MAX_CHARS}"
        )
    # One sentence only: the brief counts a second
    # sentence as filler. A sentence ends with terminal
    # punctuation followed by a space or the end of the
    # line; the dot inside a filename such as
    # utils_final_REAL.py ends nothing, so the audit
    # looks for ". " / "! " / "? " boundaries instead
    # of raw dots.
    for mark in (". ", "! ", "? "):
        if mark in text:
            raise SystemExit(
                "entry text must be a single sentence"
            )


def main() -> None:
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
