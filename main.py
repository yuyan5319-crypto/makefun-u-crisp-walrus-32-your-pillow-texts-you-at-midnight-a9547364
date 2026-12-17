"""Your Pillow Texts You at Midnight.

One short line: the pillow has been keeping score all night, and at
midnight it finally opens negotiations.
"""

import os
import re

LINE = (
    "You flipped me 47 times, drooled on my good side, and still chose "
    "the couch on Tuesday, so from tonight the cold side is mine."
)


def check(line: str) -> None:
    """Gate self-check: 1-140 chars, one sentence, closing period."""
    assert 1 <= len(line) <= 140, len(line)
    assert line.endswith("."), line
    assert len(re.findall(r"[.!?](?:\s|$)", line)) == 1, line


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
