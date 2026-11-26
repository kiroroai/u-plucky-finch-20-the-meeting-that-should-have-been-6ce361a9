"""The Meeting That Should Have Been an Email -- one-line entry.

Writes the single joke line to /output/entry.txt.
"""

import os

LINE = "This meeting could have been an email, but then nobody would have heard me say 'let's circle back' with a straight face."


def main():
    if not 1 <= len(LINE) <= 200:
        raise ValueError("entry line must be 1 to 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
