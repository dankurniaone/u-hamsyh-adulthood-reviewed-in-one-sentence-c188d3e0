"""Adulthood, Reviewed in One Sentence.

Writes the review to /output/entry.txt. One line, 20 words, 99
characters. The line is baked in: no network, no packages, nothing to
fetch at grade time.
"""

import os

LINE = "One star. Paid $40 for a chair and still eat dinner standing over the sink like it is a drive-thru."

DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.txt")


def main():
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {DEST} ({len(LINE)} chars, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
