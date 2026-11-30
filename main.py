#!/usr/bin/env python3
"""Write the Monday morning commit message to entry.txt.

The message is fixed text, so every run produces the exact same bytes.
Nothing is fetched, nothing is random, nothing leaves this process:
the program only validates the line against the 1-200 character gate
and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (/output/entry.txt
when the variable is unset), with no trailing newline.

The line itself is a deadpan revert message: Friday's 5pm deploy
looked fine all weekend, but only because nobody had tried using
production yet -- the moment Monday morning's first real users
arrived, it fell over. The joke is the reversal: a deploy that
"worked" for two whole days had never actually been tested by a
single user, and the person typing this knows exactly whose Friday
afternoon shortcut is being reverted.
"""

import sys
from os import environ
from pathlib import Path

ENTRY = (
    "fix: revert Friday's 5pm deploy, which worked all weekend "
    "only because no one tried using it until Monday morning"
)

MIN_CHARS = 1
MAX_CHARS = 200


def check_entry(text: str) -> None:
    """Refuse anything outside the gate before a single byte is written."""
    if not text.strip():
        raise SystemExit("entry is blank")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} characters, gate is 1-200")
    # The brief asks for one sentence in commit-message voice: a line
    # break inside the text would make it two lines, not one message.
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")


def write_entry(text: str) -> Path:
    """Write the entry with no trailing newline; return the file path."""
    target = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character in the file.
    target.write_text(text, encoding="utf-8")
    return target


def main() -> int:
    check_entry(ENTRY)
    target = write_entry(ENTRY)
    print(f"{target}: {len(ENTRY)} characters")
    return 0


if __name__ == "__main__":
    sys.exit(main())
