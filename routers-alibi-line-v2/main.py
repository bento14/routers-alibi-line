#!/usr/bin/env python3
"""The Router's Alibi — writes the router's excuse to /output/entry.txt.

The line is the WiFi router's own excuse for dropping the connection at the
worst possible moment, kept to a single line of at most 140 characters.
"""

import sys
from pathlib import Path

LINE = (
    "I dropped the second you told your date 'I'm a great listener' "
    "— I laughed so hard I forgot how to router."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(line: str) -> None:
    """Check the line satisfies the competition gate before writing."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    # Read the file back and confirm it holds exactly the validated line.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != LINE:
        raise ValueError("written entry does not match the validated line")
    print(f"Wrote {len(LINE)}-character entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
