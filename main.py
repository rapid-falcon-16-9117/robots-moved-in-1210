import os
from pathlib import Path

LINE = 'Our chore chart, week 9: Roomba does floors, fridge does shopping, and I "supervise" from the couch they bought me.'

assert "\n" not in LINE and 1 <= len(LINE) <= 240, len(LINE)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
