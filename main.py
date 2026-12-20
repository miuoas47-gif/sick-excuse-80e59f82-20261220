#!/usr/bin/env python3
"""Write a one-line excuse for calling in sick to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I can't come in \u2014 I sneezed at 3 a.m. and my smart "
    "speaker ordered soup, tissues, and last rites."
)


def validate(excuse: str) -> None:
    """Enforce the competition's one-line, 160-character limit."""
    if excuse != excuse.strip():
        raise ValueError("Excuse must not have leading or trailing space.")
    if not 1 <= len(excuse) <= 160:
        raise ValueError("Excuse must be between 1 and 160 characters.")
    if len(excuse.splitlines()) != 1:
        raise ValueError("Excuse must be a single line.")
    if not excuse.isprintable():
        raise ValueError("Excuse must contain only printable characters.")


def main() -> None:
    validate(EXCUSE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
