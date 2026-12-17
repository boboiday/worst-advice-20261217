"""Emit the single-line entry for the worst-advice bounty."""

import os
from pathlib import Path

# One breath, one line: the barber's directions rule and its cake-shaped cost.
LINE = 'My barber said "real men never ask directions," so I drove past my wedding venue twice and arrived after they\'d cut the cake.'


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must stay on one line"
    assert 1 <= len(LINE) <= 140, f"entry length {len(LINE)} is outside 1..140"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
