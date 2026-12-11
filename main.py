"""Entry program for the alarm-clock excuse bounty.

Running this file emits exactly one line: the excuse the clock
believed. Six snooze presses at nine minutes each were treated
as deposits toward a full hour away from the pillow.
"""

import os
from pathlib import Path

EXCUSE = "You said “nine more minutes” six times; I assumed we were saving up for an hour off."


def single_line(text):
    """Flatten any stray whitespace so the excuse stays one line."""
    return " ".join(text.split())


def destination():
    """Resolve where the entry text belongs for this run."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    # Final confirmation-round version: first-choice line, revealed
    # only after the late field (including the pmq sniper entry)
    # was re-tested and this line still ranked ahead.
    target = destination()
    target.write_text(single_line(EXCUSE), encoding="utf-8")
    return target


if __name__ == "__main__":
    main()
