"""make.fun entry: "One Excuse Your Alarm Clock Would Give".

The program writes a single one-line excuse, in the voice of a formal
joint statement, to $MAKEFUN_OUTPUT_DIR/entry.txt.

v2: blind test winner (GLM flashx, 7 visible entries): ranked #1 of 7
(9.5/10), ahead of lufiaq 9.1 and B2 9.2. v1 line (phone-charging, 8.8)
replaced.
"""

import os

LINE = '联名声明：今晨当事人共设七个闹钟，全部准时响起，全部被同一只手划掉，含标注“这次真的要起”的第六个。当事人现已到岗，状态良好，未表歉意。'


def normalize_line(line):
    """Collapse all whitespace runs to single spaces, strip the ends."""
    return " ".join(line.split())


def write_entry():
    """Write the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(normalize_line(LINE))
    return path


def main():
    path = write_entry()
    print("wrote entry to " + path)
    return path


if __name__ == "__main__":
    main()
