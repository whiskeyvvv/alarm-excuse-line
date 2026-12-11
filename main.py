"""make.fun entry: "The Alarm Clock Believed It".

One line, at most 140 characters: a funny excuse an alarm clock
could have believed. The program writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt.

T-30 confirmation swap: the hidden first-choice line replaces the
second-choice placeholder after the confirmation PVP ranked it
ahead of the submitted line and inside the paid places.
"""

import os

LINE = "You said “nine more minutes” six times; I assumed we were saving up for an hour off."


def normalize_line(line):
    """Collapse whitespace runs so the entry stays a single line.

    The snooze arithmetic is the joke: six presses of nine minutes
    banked as savings toward an hour off. Keep the line verbatim.
    """
    return " ".join(line.split())


def write_entry():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(normalize_line(LINE))
    return path


if __name__ == "__main__":
    write_entry()
