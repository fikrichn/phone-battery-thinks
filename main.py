#!/usr/bin/env python3
"""A tiny confession spoken in the voice of a nearly empty phone battery.

The program holds one carefully trimmed sentence, checks that the
sentence obeys the bounty limits, stores it as the official entry,
and then reads the stored copy back to prove nothing drifted.
"""

import os
import sys


# The single sentence this entry submits. It is kept as one literal so
# reviewers can see the whole payload at a glance, with no assembly
# tricks, no templates, and no hidden pieces joined at runtime.
LINE = "3%: you watched a stranger organize his fridge for an hour while your charger sat in the bag you packed—that's your whole personality."

# Hard ceiling for the sentence length, counted in characters.
MAX_CHARS = 200

# Where the finished entry belongs once every check has passed.
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def complain(problem):
    """Stop the run loudly instead of writing a questionable entry."""
    print(f"entry rejected: {problem}", file=sys.stderr)
    raise SystemExit(1)


def inspect_sentence(candidate):
    """Return the candidate only when it satisfies every rule.

    Rules enforced here, in plain order:
    - the value must actually be text;
    - it must contain at least one character;
    - it must stay within the character ceiling;
    - it must live on exactly one line;
    - neither end may carry stray whitespace.
    """
    if not isinstance(candidate, str):
        complain("the sentence is not text at all")
    if len(candidate) < 1:
        complain("the sentence is empty")
    if len(candidate) > MAX_CHARS:
        complain(f"the sentence runs to {len(candidate)} characters")
    if "\n" in candidate or "\r" in candidate:
        complain("the sentence spills onto more than one line")
    if candidate != candidate.strip():
        complain("the sentence has whitespace clinging to an edge")
    return candidate


def store_entry(sentence):
    """Write the sentence to the entry file, byte for byte.

    The output folder is created when missing. The file is written
    as UTF-8 and deliberately gets no trailing newline, so the bytes
    on disk match the sentence exactly and nothing extra sneaks in.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)


def confirm_entry(sentence):
    """Read the entry back and demand an exact match.

    This guards against truncated writes, encoding surprises, or a
    stray newline appearing where none was invited.
    """
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        recovered = handle.read()
    if recovered != sentence:
        complain("the stored entry does not match the sentence")


def double_check_length(sentence):
    """Belt-and-braces length guard, kept apart from the first pass.

    Even though inspect_sentence already counted the characters,
    this second look makes the ceiling impossible to bypass if the
    earlier checks are ever rearranged during future tinkering.
    """
    counted = len(sentence)
    if counted < 1 or counted > MAX_CHARS:
        complain(f"length guard tripped at {counted} characters")
    return sentence


def main():
    """Validate, store, verify, and finally show the sentence."""
    sentence = double_check_length(inspect_sentence(LINE))
    store_entry(sentence)
    confirm_entry(sentence)
    print(LINE)


if __name__ == "__main__":
    main()
