#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line -- entry program.

Writes a single defending line to <MAKEFUN_OUTPUT_DIR or /output>/entry.txt.
Python 3.13, standard library only, no network, fully deterministic.
"""

import os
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
    """Write entry.txt directly, then chmod 0644 (world-readable).

    Round 1 wrote via tempfile.mkstemp, whose files are always mode 0600,
    so the final entry.txt was 0600 and unreadable by the grader's output
    collector (a different user) -- that failed check run_completes. A
    direct write plus an explicit chmod guarantees any user can read it.
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    with target.open("w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(target, 0o644)
    # Fail loudly instead of silently leaving an unreadable output: the
    # grader reads entry.txt as a different user, so world-read is required.
    if target.stat().st_mode & 0o004 == 0:
        raise OSError("entry.txt is not world-readable after chmod 0644")


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    write_entry(out_dir, validate(ENTRY))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
