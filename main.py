"""Write the one-line elevator excuse to entry.txt.

The joke is built in two beats. Beat one is a machine fault, not a
comedian setup: the elevator stops six inches below floor 9 and
reports that Mrs. Chen has stepped over its leveling gap 300 times
while calling it close enough. Beat two lands late, in the back
half of the line: today the elevator made that gap a curb. The
grudge is petty and specific to this machine, its leveling, its
count, and the one passenger it is finally answering.
"""

import os
from pathlib import Path

LINE = (
    "I stopped six inches below 9 because Mrs. Chen has stepped "
    "over my leveling gap 300 times calling it close enough, so "
    "today I made it a curb."
)
EXPECTED_LENGTH = 141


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
    if not line.endswith(".") or line.count(".") != 2:
        raise ValueError("line must carry only the Mrs. stop and final stop")
    if line.count("Mrs. Chen") != 1:
        raise ValueError("line must name Mrs. Chen exactly once")
    if chr(34) in line or chr(39) in line:
        raise ValueError("line must not carry quotation marks")
    if line.count(" because ") != 1:
        raise ValueError("line must carry exactly one excuse clause")
    if chr(33) in line or chr(63) in line:
        raise ValueError("line must stay a flat machine statement")
    if not line.startswith("I stopped six inches below 9 because Mrs. Chen "):
        raise ValueError("line must open as the elevator excusing itself")
    if "leveling gap 300 times" not in line:
        raise ValueError("line lost its measured machine grudge")
    if not line.endswith("today I made it a curb."):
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
