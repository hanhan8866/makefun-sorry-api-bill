#!/usr/bin/env python3
"""Sorry About the API Bill.

Writes the single apology message to /output/entry.txt, exactly as written,
no trailing newline, UTF-8.
"""
import os

LINE = "Sorry about the $900 AI bill; I asked the model how to cut costs, and it's still thinking."

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
# not only white space. Refuse to write an entry that would be invalid.
if not (1 <= len(LINE) <= 140 and LINE.strip()):
    raise SystemExit("entry line fails the 1-140 character gate")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
