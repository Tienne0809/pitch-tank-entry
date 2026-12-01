"""Pitch Tank entry writer.

Writes the fixed judged pitch text to /output/entry.txt.
The pitch is intentionally unhelpful by design — a waterproof
towel that repels water instead of absorbing it.
"""

from pathlib import Path

ENTRY_PITCH_TEXT = (
    "The Waterproof Towel: repels 100% of water on contact, so you stay soaked "
    "while it stays bone dry. It does its one job perfectly — just not for you. "
    "Investors, please: I have 40,000 of these."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_PITCH_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
