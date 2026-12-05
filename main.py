#!/usr/bin/env python3
"""Nightshift tagline entry for make.fun.

Writes one tagline (under fifteen words) to /output/entry.txt, the path
the program/v1 harness grades. The line names what Nightshift measures
(the real x402 agent-payments economy, on-chain), makes a concrete
claim (it counts that economy), and carries the honesty angle
(it corrects itself in public).
"""

from pathlib import Path

TAGLINE = (
    "Nightshift counts the real x402 agent-payments economy on-chain, "
    "and corrects itself in public."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate, mirrored from the kit rules: entry.txt must be UTF-8 text of
    # 1 to 100 characters, and the tagline must stay under fifteen words.
    # Fail loudly here rather than shipping an invalid artifact.
    words = TAGLINE.split()
    assert 1 <= len(TAGLINE) <= 100, f"tagline is {len(TAGLINE)} chars"
    assert len(words) < 15, f"tagline is {len(words)} words"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TAGLINE, encoding="utf-8")


if __name__ == "__main__":
    main()
