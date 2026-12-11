"""make.fun entry: "The Alarm Clock Believed It".

One line, at most 140 characters: a funny excuse an alarm clock
could have believed. The program writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "响一次是催我，响九次是咱俩协商一致——贪睡键是你出厂自带的，你有按键为证。"


def normalize_line(line):
    """Collapse whitespace runs so the entry stays a single line."""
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
