#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
<output dir>/entry.txt. The output directory follows MAKEFUN_OUTPUT_DIR:
unset -> <repo root>/out; absolute -> used as-is; relative -> resolved
from the repo root. The output directory is created if missing; it is
never deleted.
"""

import os
from pathlib import Path

LINE = (
    "Today, unpack one box, make your bed, and cook one real meal "
    "\u2014 a home starts with one small, finished thing."
)


def resolve_output_dir() -> Path:
    repo_root = Path(__file__).resolve().parent
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return repo_root / "out"
    path = Path(raw)
    if not path.is_absolute():
        path = repo_root / path
    return path


def main() -> None:
    # The gate allows 1-120 characters of UTF-8 text; fail loudly here
    # rather than shipping an entry the scorer would reject.
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry line is {len(LINE)} characters, must be 1-120")
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
