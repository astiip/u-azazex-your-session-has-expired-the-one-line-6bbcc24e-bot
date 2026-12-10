"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line to /output/entry.txt: the
"your session has expired, please log in again" notice, rewritten
so the punchline lands on the final words.
"""

import os

LINE = (
    "Your session has expired. Please log in again — "
    "your unsaved work already did, and it changed the password."
)

MAX_CHARS = 199


def check(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("line must be 1-199 characters")
    if "\n" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be blank")


def main():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
