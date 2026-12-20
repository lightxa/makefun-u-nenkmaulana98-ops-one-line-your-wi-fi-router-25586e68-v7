"""One line entry: a Wi-Fi router confesses why it dies at night.

Candidates considered:
1. I do not die at 11:47, I clock out, because your dad pays for 20 Mbps
   and expects me to carry four Zoom calls and a crypto miner.
2. Every night at 11:47 I fake my own death so you will stop streaming
   your uncle's wedding in 4K from the bathroom.
3. I die during your final boss because the cat naps on me for warmth,
   and frankly he is the only one in this house who appreciates me.

Judge reasoning: Candidate 3 wins on specificity and twist. The final
boss timing names the exact worst moment, the cat supplies a physical
cause no generic router joke uses, and the closing appreciation line
turns a technical failure into a wounded confession. The rhythm is a
clean setup, cause, then deadpan emotional punch at the very end.
"""

import os
from pathlib import Path

LINE = (
    "I die during your final boss because the cat naps on me for warmth, "
    "and frankly he's the only one in this house who appreciates me."
)
MAX_CHARS = 140


def build_entry() -> str:
    assert LINE.strip(), "entry must not be empty"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, "entry exceeds character limit"
    return LINE


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    entry = build_entry()
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
