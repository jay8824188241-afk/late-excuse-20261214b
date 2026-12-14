#!/usr/bin/env python3
"""Emit a one-sentence late excuse, checking the contest gate first."""

import sys
from pathlib import Path

# Revised line: setup and payoff kept separate so each half can be tuned.
# The joke is a tiny social disaster inflated into a travel delay.
SETUP = "Sorry I'm late — I waved back at someone who wasn't waving at me"
PAYOFF = "and the shame detour took twenty minutes."
MAX_CHARS = 160


def build_excuse() -> str:
    return f"{SETUP}, {PAYOFF}"


def gate_check(text: str) -> None:
    """Fail loudly rather than ship an entry the gate would reject."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    # Single sentence: exactly one terminal full stop, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    excuse = build_excuse()
    gate_check(excuse)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(excuse, encoding="utf-8")
    print(f"wrote {len(excuse)} chars to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
