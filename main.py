"""make.fun entry: The Wit Championship, late to the meeting.

T-30 confirmation PVP (GLM glm-5.3-flash, top-8 opponents + our three
candidates, 110 duels, no snipers): first seed #2 at 0.705, second seed
#3 at 0.640, G2 #4 at 0.595. Swap in the first seed for the T-15 close.
Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    "Sorry I'm late, the mailroom guy and I are nod-only and today "
    "he tried words, you can't walk back a hello."
)


def main():
    line = " ".join(LINE.split())
    assert line.startswith("Sorry I'm late,") and line.endswith("hello.")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print("wrote entry to " + path)


if __name__ == "__main__":
    main()
