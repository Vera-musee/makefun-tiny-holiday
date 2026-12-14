#!/usr/bin/env python3
"""Tiny holiday entry: dinner at dawn, circadian complaint filed."""
import os
from pathlib import Path
LINE = "Backwards Breakfast Day: eat dinner at dawn and let your circadian rhythm file a complaint."
assert 0 < len(LINE) <= 140 and "\n" not in LINE and LINE.endswith(".")  # holiday gate
out = Path(os.environ.get("OUTPUT_DIR", "/output")); out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
