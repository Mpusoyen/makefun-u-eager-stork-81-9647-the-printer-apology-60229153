"""Printer apology entry for make.fun.

The program produces a single file, entry.txt, containing one apology
line about a report that was eaten and the blank pages printed in
return. Nothing is read from stdin and no arguments are needed; the
only input is the MAKEFUN_OUTPUT_DIR environment variable, which
defaults to /output when it is not set. Only the standard library
is used, and the file is written without a trailing newline so the
character count stays exactly as the competition expects.
"""

import os
import sys


APOLOGY = (
    "Sorry I ate your report 3 minutes before the meeting. "
    "I printed 47 blank pages as compensation. "
    "Please refill tray 2."
)


def output_path() -> str:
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
    path = output_path()
    written = write_apology(path)
    if written != len(APOLOGY):
        raise RuntimeError(f"expected {len(APOLOGY)} chars, wrote {written}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
