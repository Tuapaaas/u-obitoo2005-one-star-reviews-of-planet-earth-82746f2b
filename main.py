"""One-Star Reviews of Planet Earth — entrypoint.

Writes one plain-text line (133 chars, gate 1-159) to /output/entry.txt.
Stdlib only, no network, no clock, deterministic. One line, one star.
"""

import os
import sys

LINE = (
    "4.5 billion years old and still no instruction manual — "
    "just gravity, Mondays, and mosquitoes that bite straight through jeans. ★☆☆☆☆"
)


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Empty only the output dir's contents, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.unlink(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
