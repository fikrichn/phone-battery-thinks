"""What Your Phone Battery Really Thinks of You.

Writes the one-line verdict to /output/entry.txt.
"""

import os

LINE = (
    "3%: you watched a stranger organize his fridge for an hour while "
    "your charger sat in the bag you packed—that's your whole personality."
)
MAX_CHARS = 200
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Enforce the bounty gates: chars, words, single line, no edge whitespace."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, must be 1..{MAX_CHARS}")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"line is {len(line.split())} words, must be <= {MAX_WORDS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    line.encode("utf-8")  # must be valid UTF-8 text


def main():
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("utf-8"):
        raise ValueError("read-back mismatch: file on disk differs from LINE")
    print(LINE)


if __name__ == "__main__":
    main()
