#!/usr/bin/env python3
"""Writes a one-line excuse for wearing pajamas all day to /output/entry.txt.

Candidates considered:
- "These aren't pajamas, they're a hostage negotiation: the couch has my
  good pants, the laundry has my dignity, and I'm not paying either
  ransom before noon." (good, but the setup is long)
- "I dressed for the job I want: unconscious, and my 2 p.m. meeting with
  the fridge just got moved up." (clean, a little generic)
- "I'm not lazy, I'm in a committed relationship with an elastic
  waistband and we're not seeing other pants right now." (warm, soft punch)
- The winner below: it gives the jeans a legal grievance, a specific
  cause (Thanksgiving), and lands the absurd courtroom verdict last,
  which reads funnier pairwise than a plain "too comfy to change" line.
"""
import os
from pathlib import Path

LINE = (
    "My jeans filed for a restraining order after Thanksgiving, so these "
    "pajamas are court-ordered supervised visitation — with my own legs, "
    "pending a waistband hearing."
)
MAX_CHARS = 200


def validate(line: str) -> None:
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars, limit {MAX_CHARS}"
    assert "\n" not in line and line == line.strip()
    for word in ("jeans", "restraining order", "pajamas", "supervised visitation"):
        assert word in line, word


def main() -> None:
    validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
