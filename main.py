#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Pure standard library, no network, no secrets.
"""

import os

ENTRY = (
    "By 31 December 2027, Bitcoin closes above $200,000 while AI data "
    "centers burn more electricity than all Bitcoin miners combined."
)


def self_check(text):
    """Enforce the competition gate: UTF-8, exactly one line, 1-180 chars,
    not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    text.encode("utf-8")  # raises if not valid UTF-8
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    return True


def main():
    self_check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    # Verify the write round-trips exactly: re-read and compare.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise RuntimeError("written entry does not match ENTRY")
    print("wrote /output/entry.txt (%d chars)" % len(ENTRY))


if __name__ == "__main__":
    main()
