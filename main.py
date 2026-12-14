#!/usr/bin/env python3
"""The Funniest One-Line Late Excuse — writes one line to entry.txt."""
import os
from pathlib import Path

TEXT = "Sorry I'm late — my reflection in the elevator spent ten minutes fixing its hair, and I couldn't leave without it."
MAX_CHARS = 160


def main() -> None:
    # Gate: 1-160 chars, single line. The joke lands on the reflection
    # being a separate, vain person the narrator refuses to abandon.
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    assert "\n" not in TEXT and TEXT == TEXT.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
