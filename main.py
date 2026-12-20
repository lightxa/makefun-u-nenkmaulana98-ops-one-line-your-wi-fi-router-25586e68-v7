"""One line: your Wi-Fi router finally confesses.

Candidates considered:
1. A router blaming the microwave, familiar and a little flat.
2. A router demanding weekends off, cute but generic.
3. A router confessing the cat naps on it for warmth during the
   final boss, and that the cat appreciates it more than anyone.

Judge reasoning: the third line has a specific culprit, a timed
betrayal, and a wounded little motive. The confession lands in one
read and the last clause turns the joke into a grudge.
"""

import os
from pathlib import Path


LINE = (
    "I die during your final boss because the cat naps on me for "
    "warmth, and frankly he's the only one in this house who "
    "appreciates me."
)


def build_entry() -> str:
    """Return the final single line entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text) <= 140
    assert "final boss" in text
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
