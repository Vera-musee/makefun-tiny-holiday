#!/usr/bin/env python3
"""Write the one-line entry for Name a Tiny Holiday for Today."""
import os
from pathlib import Path

LINE = "Backwards Breakfast Day: eat dinner at dawn and let your circadian rhythm file a complaint."
MAX_CHARS = 140


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {MAX_CHARS}")
    if "\n" in LINE or LINE != LINE.strip() or LINE[-1] not in ".!?":
        raise ValueError("entry must be one trimmed line ending with punctuation")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
