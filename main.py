"""Write the one-line elevator excuse to entry.txt.

The joke is built in two beats. Beat one is a machine reading, not a
comedian setup: the elevator stops between floors 6 and 7 and reports
its own load sensor at 1,200 pounds while counting eight passengers.
Beat two lands late, in the back half of the line: the arithmetic
implies a ninth passenger, and the elevator is simply waiting for
that ninth passenger to confess. The grudge is petty and specific to
this machine, its sensor, its count, and the people it is accusing.
"""

import os
from pathlib import Path

LINE = (
    "I stopped between 6 and 7 because my load sensor says 1,200 "
    "pounds, I count eight of you, and I am waiting for the ninth "
    "to confess."
)
EXPECTED_LENGTH = 132


def validate(line):
    """Check the brief exactly: one clean line, 1 to 160 characters."""
    if not 1 <= len(line) <= 160:
        raise ValueError("line length outside 1 to 160 characters")
    if len(line) != EXPECTED_LENGTH:
        raise ValueError("line length is not the pinned expected length")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "  " in line:
        raise ValueError("line has a double space")
    for char in line:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("line contains a control character")
    if chr(10) in line or chr(13) in line:
        raise ValueError("line is not a single line")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line does not round-trip as UTF-8")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must end with exactly one full stop")
    if chr(34) in line or chr(39) in line:
        raise ValueError("line must not carry quotation marks")
    if not line.startswith("I stopped between 6 and 7 because my "):
        raise ValueError("line must open as the elevator excusing itself")
    if "load sensor says 1,200 pounds" not in line:
        raise ValueError("line lost its measured machine reading")
    if not line.endswith("waiting for the ninth to confess."):
        raise ValueError("line lost its late punchline")


def main():
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    validate(written)
    if written != LINE:
        raise ValueError("written entry does not match the chosen line")
    print("wrote entry.txt with", len(written), "characters")


if __name__ == "__main__":
    main()
