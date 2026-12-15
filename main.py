#!/usr/bin/env python3
"""Entry for make.fun: "Missed the 9 AM Call? Best One-Line Excuse Wins".

Writes one excuse line to ``entry.txt`` in the output directory
(``$MAKEFUN_OUTPUT_DIR`` when set, else ``/output``). The sealed gate
accepts UTF-8 text of 1 to 120 characters that is not only white space;
the judge then compares the line against other excuses two at a time on
believability, humour, tightness, and avoiding the worn alarm-clock,
traffic and oversleeping standards.

The line dodges all three standards: the narrator was punctual, just
punctual in the wrong meeting — a mishap anyone with two calendar
invites at 9 AM can picture, with the laugh saved for the confident
nodding at strangers.
"""

import os
import sys

# 102 characters, one line, plain UTF-8.
EXCUSE = (
    "Sorry — I joined at 9:00 sharp, just the wrong meeting, "
    "where I nodded confidently for eleven minutes."
)

MIN_CHARS = 1
MAX_CHARS = 120


def build_entry() -> str:
    """Return the exact text for entry.txt, trailing newline included."""
    return EXCUSE + "\n"


def check_gate(text: str) -> None:
    """Fail loudly if the text would not pass the sealed gate."""
    body = text.strip()
    if not body:
        raise ValueError("entry is only white space")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(body) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(body)} characters, gate allows "
            f"{MIN_CHARS} to {MAX_CHARS}"
        )
    text.encode("utf-8")  # raises if not encodable as UTF-8


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    text = build_entry()
    check_gate(text)

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)

    # Read back and confirm the file on disk is byte-for-byte the entry.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != text.encode("utf-8"):
        raise OSError(f"{path} does not match the entry text")

    print(f"wrote {path}: {len(EXCUSE)} characters, one line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
