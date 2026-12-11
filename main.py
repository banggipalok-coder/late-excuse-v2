#!/usr/bin/env python3
"""Cat Hostage 2FA — emit the excuse, prove it fits the brief."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry — my two-factor code went to my old phone, in a drawer, behind "
    "my cat, who took the hallway hostage, does not negotiate, and let the "
    "code expire twice."
)
LIMIT = 200


def destination() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen) / "entry.txt"
    if Path("/output").exists():
        return Path("/output/entry.txt")
    return Path(__file__).parent / "output" / "entry.txt"


def run() -> int:
    assert EXCUSE.strip() == EXCUSE and "\n" not in EXCUSE
    assert len(EXCUSE) <= LIMIT, f"{len(EXCUSE)} chars over {LIMIT}"
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)
    print(f"verified {len(EXCUSE)}/{LIMIT} chars, single line, saved to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
