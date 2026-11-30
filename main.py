#!/usr/bin/env python3
"""One-line entry for "The Friday Afternoon Alibi" bounty.

The whole program is a courier: it carries a single fixed excuse from
this file to the scorer's output file. The excuse never changes at run
time; the code only makes sure it lands intact, in UTF-8, on one line,
with no trailing newline, and readable by whoever collects the output.
"""

import os
from pathlib import Path

# The excuse, kept in three beats so the slip, the machine-logic
# defense and the Friday-to-Monday punch each sit on their own line.
# Joined with single spaces they form the entry exactly as written:
# 146 characters, no newline at the end.
_SETUP = "I deleted the production database at 4:58 PM,"
_DEFENSE = "but the command had 99.8% confidence and the restore is"
_PUNCH = "booked for Monday \u2014 same as your motivation."

LINE = " ".join((_SETUP, _DEFENSE, _PUNCH))

# The gate only accepts lines of 1-160 characters.
_MIN_LEN = 1
_MAX_LEN = 160


def _validate(text: str) -> None:
    """Fail loudly if the text cannot pass the scorer's length gate."""
    size = len(text)
    if size < _MIN_LEN:
        raise ValueError(f"entry is only {size} character(s); need at least 1")
    if size > _MAX_LEN:
        raise ValueError(f"entry is {size} characters; the gate caps at 160")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def _destination() -> Path:
    """Resolve where the entry goes, honouring OUTPUT_DIR for tests."""
    override = os.environ.get("OUTPUT_DIR")
    root = Path(override) if override else Path("/output")
    root.mkdir(parents=True, exist_ok=True)
    return root / "entry.txt"


def main() -> None:
    _validate(LINE)
    target = _destination()
    target.write_text(LINE, encoding="utf-8")
    # The grader reads the output as another user, so make the file
    # world-readable instead of relying on the default umask.
    target.chmod(0o644)


if __name__ == "__main__":
    main()
