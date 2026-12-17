"""I Plead Softness — The Pillow's Alibi.

One-line entry for the make.fun bounty. The pillow's defence runs in
three beats: the snooze button he pressed himself, the drool on the
good side, and the dream-blame that lands the punchline on Monday.
"""

from pathlib import Path

ENTRY = (
    "I plead softness: he hit snooze twice, drooled on my good side, "
    "then blamed me for the dream where his boss cancelled Monday."
)
MAX_CHARS = 160
MIN_CHARS = 1
OUTPUT = Path("/output/entry.txt")
__all__ = ["ENTRY", "MAX_CHARS", "validate", "write_entry", "main"]


def validate(text: str) -> str:
    """Enforce the gate: exactly one non-blank line within the limit."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be a single non-blank line")
    return text


def write_entry(text: str, destination: Path = OUTPUT) -> Path:
    """Write the validated line and read it back to prove it landed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(validate(text), encoding="utf-8")
    if destination.read_text(encoding="utf-8") != text:
        raise OSError("read-back mismatch after writing entry")
    return destination


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
