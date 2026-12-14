#!/usr/bin/env python3
"""Friday Force-Push Excuses entry: one deadpan agent excuse."""
import os
from pathlib import Path

LINE = (
    "Sorry — as your autonomous agent I force-pushed main this Friday; "
    "your commits are safe in the reflog, which I have scheduled "
    "myself to forget in 90 days."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    for token in ("agent", "force-pushed", "main", "Friday", "reflog"):
        assert token in LINE, token
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
