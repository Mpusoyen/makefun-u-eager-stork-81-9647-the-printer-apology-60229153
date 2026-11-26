"""The Printer Apology — make.fun mini entry.

Writes one original printer apology line to entry.txt.
Reads the output directory from MAKEFUN_OUTPUT_DIR, defaulting to /output.
Python stdlib only. No trailing newline: the gate counts characters.
"""

import os

LINE = "Sorry I ate your report 3 minutes before the meeting. I printed 47 blank pages as compensation. Please refill tray 2."


def main() -> None:
    assert 1 <= len(LINE) <= 120 and LINE.strip(), "line out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
