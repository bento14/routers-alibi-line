#!/usr/bin/env python3
"""The Router's Alibi: write the router's excuse to /output/entry.txt.

One funny line, 140 characters or fewer, in the voice of a WiFi router
explaining why it dropped the connection at the worst possible moment.
"""

import os

LINE = "I heard you say 'I do' and panicked. I have commitment issues and, honestly, so does my signal."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140


def main():
    line = LINE.strip()
    if not line:
        raise SystemExit("entry line is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry line is {len(line)} chars, over the {MAX_CHARS} limit")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
