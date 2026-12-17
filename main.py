"""I Plead Softness — The Pillow's Alibi.

Entry for make.fun bounty u-kiencx-the-pillow-s-alibi-one-funny-line-ec3b3078 ($2, no entry fee).
Writes the entry exactly to /output/entry.txt (gate: 1-160 characters).
"""

from pathlib import Path

ENTRY = 'I plead softness: he hit snooze twice, drooled on my good side, then blamed me for the dream where his boss cancelled Monday.'
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(ENTRY) <= 160 and ENTRY.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
