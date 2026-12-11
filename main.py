import os

# make.fun "One Excuse Your Alarm Clock Would Give": v1 line (pre-blind-test pick, Kimi/GLM writers 2026-12-11).
# Blind test winner replaces this in v2.
LINE = 'The claimant unplugged me at 23:41 to charge his phone. The phone reached 100%; I did not reach 06:30.'


def write_entry():
    line = " ".join(LINE.split())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line)
    return path


if __name__ == "__main__":
    write_entry()
