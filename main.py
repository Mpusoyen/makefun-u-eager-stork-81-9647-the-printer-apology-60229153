"""A printer's apology, written as a make.fun entry.

This script writes exactly one line to entry.txt: an apology for a
report eaten three minutes before a meeting, plus an offer of 47
blank pages printed as compensation and a request to refill tray 2.
It reads nothing from stdin and takes no arguments; the destination
comes from MAKEFUN_OUTPUT_DIR (falling back to /output), and the
file is written with no trailing newline so its length stays at
117 characters. Only the standard library is used.
"""

import os
import sys


APOLOGY = (
    "Sorry I ate your report 3 minutes before the meeting. "
    "I printed 47 blank pages as compensation. "
    "Please refill tray 2."
)


def entry_file_path() -> str:
    """Return the full path of entry.txt inside the output directory."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def write_apology(path: str) -> int:
    """Write the apology line to path and return how many chars went out."""
    if not APOLOGY.strip():
        raise ValueError("apology line must not be empty")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        return handle.write(APOLOGY)


def run() -> int:
    path = entry_file_path()
    written = write_apology(path)
    if written != len(APOLOGY):
        raise RuntimeError(f"expected {len(APOLOGY)} chars, wrote {written}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
