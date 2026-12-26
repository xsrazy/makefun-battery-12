#!/usr/bin/env python3
"""Two Weeks' Notice: the funniest one-line excuse a phone battery
at twelve percent could give. Writes the line to /output/entry.txt."""

import os

LINE = "Twelve percent is my two weeks' notice. You ignored the first eleven."


def main():
    # Sealed gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line outside the 1-140 gate"
    LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
