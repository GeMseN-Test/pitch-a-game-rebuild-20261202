#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes the one-line game pitch to /output/entry.txt (the sealed gate
checks 1-140 UTF-8 characters). The pitch itself is a single constant
below; the program only writes it out, deterministically.
"""

import os

# The pitch: TUTORIAL TOM — the tutorial NPC 10,000 players skipped
# unionizes the NPCs and walks out mid-boss-fight. (105 characters)
PITCH = (
    "TUTORIAL TOM: 10,000 players skipped your dialogue, "
    "so you unionize the NPCs and walk out mid-boss-fight."
)


def main() -> None:
    # One deterministic write: no randomness, no network, no input files.
    text = PITCH.strip()
    assert 1 <= len(text) <= 140, f"pitch must be 1-140 chars, got {len(text)}"
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
