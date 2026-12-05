#!/usr/bin/env python3
"""Entry program for make.fun bounty "The Pettiest Line a Program Ever Delivered".
Writes the entry line to /output/entry.txt. Deterministic: fixed text, no
network, no clock, no randomness.

The line is built from its two beats — the setup (the program waits for
the worst possible moment) and the punchline (its own cheerful sign-off,
quoted verbatim) — joined with a single space.
"""
from pathlib import Path

SETUP = (
    "It waited until I'd typed the final sentence of my unsaved essay, "
    "then updated, restarted, and greeted me with:"
)
PUNCHLINE = "\"You're all set.\""

TEXT = SETUP + " " + PUNCHLINE + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
