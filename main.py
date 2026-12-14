#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You — make.fun entry.

Writes one line in the voice of a phone battery at 3% charge to
/output/entry.txt. Deterministic: the same verdict on every run.

Drafting notes (judged on funniness, relatability, economy):
  - The battery is a deadpan witness, not a complainer: it simply
    reports the one choice that drained it.
  - The specific detail is filming a 40-minute sunset and then
    rewatching it at full brightness in the car.
  - "Like the sky needed a sequel" is the dry closing judgment, and
    the whole line stays inside 25 words and 200 characters.
"""

import os

LINE = (
    "I'm at 3% because you filmed a 40-minute sunset, then rewatched "
    "it at full brightness in the car like the sky needed a sequel."
)

MAX_CHARACTERS = 200
MAX_WORDS = 25
EXPECTED_WORDS = 24
EXPECTED_CHARACTERS = 126


def main() -> None:
    assert len(LINE) == EXPECTED_CHARACTERS, len(LINE)
    assert 1 <= len(LINE) <= MAX_CHARACTERS, len(LINE)
    assert len(LINE.split()) == EXPECTED_WORDS, len(LINE.split())
    assert len(LINE.split()) <= MAX_WORDS
    assert LINE.strip() == LINE
    assert "\n" not in LINE
    print(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the gate counts every character.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
