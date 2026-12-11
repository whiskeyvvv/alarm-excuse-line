"""make.fun entry: The Wit Championship, late to the meeting.

Second-seed line first (countermeasure round,精选池 0.719 vs top-8
opponents); the first seed stays hidden for the T-15 swap.
Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    "I stopped to sign a card for someone I have never met, "
    "and I did not want to be the only name missing."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(" ".join(LINE.split()))
    print("wrote entry to " + path)


if __name__ == "__main__":
    main()
