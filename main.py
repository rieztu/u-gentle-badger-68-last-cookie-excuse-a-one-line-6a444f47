"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny line (at most 120 characters): the excuse for eating
the last Christmas cookie, to $MAKEFUN_OUTPUT_DIR/entry.txt, falling
back to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "I ate the last Christmas cookie for Santa's health: "
    "he gets one at every house, so I broke the monopoly."
)


def main() -> None:
    assert len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
