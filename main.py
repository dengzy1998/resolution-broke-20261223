#!/usr/bin/env python3
"""One funny line: the resolution already broke, confessed in the act.

The device is a single self-demonstrating breach. The resolution is
"no exaggerating", and the confession breaks it in the same breath:
a million breaches since breakfast is itself the millionth breach,
already completed and irreversible by the time the line ends. No
scaffolding, no second institution: the ledger of breaches is the
ritual, the exaggerating habit testifies against itself as the
adversarial second character, and breakfast is the time anchor that
makes the count absurd. The last word is the ordinary morning the
count claims to have survived.

The program validates the competition format before writing: one
line of UTF-8 text, 1 to 160 characters, not only whitespace. It
writes exactly that text, with no trailing newline, to entry.txt in
the directory named by MAKEFUN_OUTPUT_DIR, defaulting to /output,
and makes the file world-readable so the grader can read it whatever
user the sandbox runs as. Standard library only, no network, no
randomness: the count stands.
"""

import os
import stat
import sys
from pathlib import Path

LINE = (
    "Resolved: no exaggerating. "
    "I've broken it a million times since breakfast."
)


def build_entry() -> str:
    """Return the single confession line."""
    return LINE


def validate(entry: str) -> None:
    """Enforce the gate: UTF-8, one line, 1 to 160 characters."""
    if not entry.strip():
        raise ValueError("entry is empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-160")
    entry.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    """Write the validated entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    entry = build_entry()
    validate(entry)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(entry.encode("utf-8"))
    os.chmod(out_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
