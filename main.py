"""The worst sentence in a code review.

Writes the entry for make.fun's "The Worst Sentence in a Code Review"
bounty to ``<MAKEFUN_OUTPUT_DIR>/entry.txt``.

The line is a reviewer's verdict on a late-night bugfix: the bug is the
line written at 2 a.m., and the fix is the line written at 3 a.m. right
underneath it. The humour is the twist -- the "fix" was written an hour
later, in the same bleary state, by the same person, in the same place.

Deterministic: the line is a constant, so every run writes identical
bytes. Standard library only.
# The 2 a.m. line never stands alone; the 3 a.m. line inherits the same fog.
"""

import os
import sys

LINE = (
    "I found the bug: it's the line you wrote at 2 a.m., and the fix "
    "is the line you wrote at 3 a.m. right underneath it."
)

MAX_CHARS = 280


def main() -> int:
    # Gate rules, checked here before writing: UTF-8 text of 1-280
    # characters, not only white space, and a single line.
    if not LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("entry must be one non-blank line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"entry is {len(LINE)} characters, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
