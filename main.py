#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts — entry program.

Writes one line (<=199 chars): the 'your session has expired, please
log in again' notice, rewritten as funny and as painful as possible,
to /output/entry.txt.

Entry (165 chars):
Your session has expired. Please log in again. Your unsaved work
didn't crash — it watched you type for an hour, packed its bags,
and left you for someone who saves.
"""

import os
from pathlib import Path

ENTRY = (
    "Your session has expired. Please log in again. "
    "Your unsaved work didn't crash \u2014 it watched you type for an hour, "
    "packed its bags, and left you for someone who saves."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "http" not in ENTRY.lower(), "no links allowed"
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
