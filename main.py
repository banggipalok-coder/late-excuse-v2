#!/usr/bin/env python3
"""Print and validate the one-line excuse for being late (max 200 chars)."""

import os
import sys
from pathlib import Path

LINE = (
    "Sorry — my two-factor code went to my old phone, in a drawer, behind "
    "my cat, who took the hallway hostage, does not negotiate, and let the "
    "code expire twice."
)
MAX_CHARS = 200


def validate(line: str) -> list[str]:
    problems = []
    if not line.strip():
        problems.append("line is empty")
    if "\n" in line or "\r" in line:
        problems.append("line must be exactly one line")
    if len(line) > MAX_CHARS:
        problems.append(f"{len(line)} characters; limit is {MAX_CHARS}")
    if line != line.strip():
        problems.append("line must not have leading or trailing spaces")
    return problems


def output_path() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    out = output_path()
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"OK: {len(LINE)}/{MAX_CHARS} characters, one line -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
