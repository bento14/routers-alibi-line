#!/usr/bin/env python3
"""The Router's Alibi: write the router's excuse to /output/entry.txt.

One funny line, 140 characters or fewer, in the voice of a WiFi router
explaining why it dropped the connection at the worst possible moment.
"""

import os

LINE = "I dropped the second you told your date 'I'm a great listener' — I laughed so hard I forgot how to router."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140


def validate(line):
    """The gate only accepts 1-140 chars of real text, so check before writing."""
    text = line.strip()
    if not text:
        raise SystemExit("entry line is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    if text != line:
        raise SystemExit("entry line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry line must be a single line")
    return text


def clear_output_dir(path):
    """Remove only the contents of the output dir, never the directory itself."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        entry = os.path.join(path, name)
        if os.path.isfile(entry) or os.path.islink(entry):
            os.remove(entry)


def main():
    line = validate(LINE)
    clear_output_dir(OUTPUT_DIR)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
