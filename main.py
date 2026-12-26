"""Battery at 12 Percent: The Funniest One-Line Excuse.

Writes the entry line to /output/entry.txt (the gate file, 1-140
characters) and prints it to stdout.
"""

from pathlib import Path

LINE = "I didn't run out at 12%; I spent the rest refusing to send that 2 a.m. text to your ex."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry line outside the 1-140 character gate"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
