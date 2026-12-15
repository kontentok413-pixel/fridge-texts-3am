"""Bounty entry for "The Fridge Texts at 3AM".

Chosen line voices the fridge as a slightly needy, observant appliance hurt by
the classic 3am routine: turning on its little light only for the owner to
stare at ancient condiments, sigh, and shut the door in defeat.
"""

import os
from pathlib import Path

# Single-line 3am text message (1-160 chars), revised to cut setup filler
# and ground the observation in a concrete condiment and hurt reaction.
LINE = (
    "i turn my little light on at 3am and you stare at the 2022 mustard, "
    "sigh, and shut the door like i'm the problem."
)


def main() -> None:
    if "\n" in LINE or "\r" in LINE or LINE != LINE.strip():
        raise ValueError("Entry must be a single trimmed line of text.")
    if not (1 <= len(LINE) <= 160):
        raise ValueError(f"Entry length must be 1-160 characters, got {len(LINE)}.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
