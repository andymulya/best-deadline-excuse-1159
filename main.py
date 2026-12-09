"""Sent at 11:59, Landed 12:04 — one line for make.fun bounty u-cukimbekk-best-excuse-wins-ff0b70e9.

Standard library only. Fully deterministic: the same bytes on every run.
A sayable deadline excuse with specific times and an understatement turn.
"""

import os
from pathlib import Path

LINE = 'I hit send at 11:59 and watched the attachment finish at 12:04, buffering like it knew my career was in there.'
MAX_CHARS = 140


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, must be 1-{MAX_CHARS}")
    if not any(not c.isspace() for c in LINE):
        raise ValueError("line must contain a non-whitespace character")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    dest = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(LINE, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != LINE:
        raise ValueError("entry.txt on disk does not match the line")


if __name__ == "__main__":
    main()
