"""The Only Explanation.

Entry for Houseplant's One-Line Complaint: Comedy Sprint.
A thirsty houseplant has stopped believing in neglect and
settled on bereavement instead. This program writes that
single complaint line to /output/entry.txt after checking
that it fits the one-line, 1-160 character gate.
"""

import os
import sys

ENTRY = (
    "Day 7 without water \u2014 I told the spider plant you died. "
    "It was the only explanation that made sense."
)
OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(line):
    """Raise ValueError unless line satisfies the entry gate."""
    if not line:
        raise ValueError("entry line must not be empty")
    if line != line.strip():
        raise ValueError("entry line must not have surrounding padding")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            "entry length %d is outside %d-%d characters"
            % (len(line), MIN_LENGTH, MAX_LENGTH)
        )
    return line


def write_entry(line, path):
    """Write line as UTF-8 with no extra trailing newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main():
    line = validate(ENTRY)
    write_entry(line, OUTPUT_PATH)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
