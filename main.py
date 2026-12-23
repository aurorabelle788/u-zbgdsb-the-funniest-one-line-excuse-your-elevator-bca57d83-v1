#!/usr/bin/env python3
"""Write one deadpan excuse, in the elevator's own first-person voice.

The joke is built from a specific grudge rather than a generic need for
rest: a particular floor, a particular passenger, and a small indignity
the elevator has clearly been keeping score of. The final phrase is the
punchline, so the line stays plain and mechanical until it lands.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Improved line, after testing alternatives against petty detail, machine
# voice, and a late punchline: "again" makes the stop a repeat protest,
# "daily" turns a one-off annoyance into a routine the elevator has been
# keeping score of, "my 5 button" names the exact control being fouled
# (and it is the intern's own floor), and "I have logged this as" gives
# the elevator a deadpan maintenance-log voice instead of putting the
# joke in the intern's mouth. The plain, mechanical build-up still saves
# "vertical dining" for the very end.
LINE = (
    "I stopped between 4 and 5 again because the intern from 5 eats tuna "
    "in me daily and wipes his fingers on my 5 button; I have logged this "
    "as vertical dining."
)


def validate(line: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not line.strip():
        raise ValueError("entry must be non-blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if line.startswith(('"', "'")) and line.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in quotation marks")
    # The line is plain English text; encoding it here proves it is
    # representable as UTF-8 before the file is touched.
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
