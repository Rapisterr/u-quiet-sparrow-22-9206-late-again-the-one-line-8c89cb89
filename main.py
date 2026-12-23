"""Late Again: write the one-line excuse to /output/entry.txt."""

import os

LINE = "Sorry I'm late — I texted 'on my way' from bed, then had to spend twenty minutes making that a true statement."


def main():
    # Gate: one line, 1-160 characters of UTF-8 text.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
