#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line -- entry program.

Writes a single defending line to <MAKEFUN_OUTPUT_DIR or /output>/entry.txt.
Python 3.13, standard library only, no network, fully deterministic.
"""

import os
import tempfile
from pathlib import Path

ENTRY = (
    "Judge, a pickle on popcorn is vinegar with a megaphone, and the butter "
    "is the only witness willing to testify that the crunch was self-defense."
)

MAX_CHARS = 199


def validate(text: str) -> str:
    """Enforce the bounty gate: UTF-8 text, 1-199 chars, one sentence."""
    text = text.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 199 limit")
    if len(text.encode("utf-8")) > MAX_CHARS:
        raise ValueError("entry is over 199 UTF-8 bytes")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def write_entry(out_dir: Path, text: str) -> None:
    """Write entry.txt atomically: temp file in the same dir, then replace,
    so a crash can never leave a half-written entry behind."""
    out_dir.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.replace(tmp, out_dir / "entry.txt")
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(out_dir, validate(ENTRY))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
