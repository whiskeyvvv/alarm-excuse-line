"""make.fun entry: Funniest One-Line Excuse for Being Late.

Free training field, internal seed PVP (astra vs Hydrogen, 6 lines,
GLM glm-5.3-flash high-thinking double round robin, 30 duels):
seed #1 is astra A3 at 0.730 (Hydrogen best H1 #2 at 0.640).
Writes one line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    "Sorry I'm late. I helped two guys load a piano into a van. "
    "Then I had to describe them to the police."
)


def main():
    line = " ".join(LINE.split())
    assert line.startswith("Sorry I'm late.") and line.endswith("police.")
    assert len(line) <= 200
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    print("wrote entry to " + path)


if __name__ == "__main__":
    main()
