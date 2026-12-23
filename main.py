#!/usr/bin/env python3
"""One-line excuse from an elevator that stopped between floors.

The whole entry is a single sentence, written deterministically to
/output/entry.txt when that directory is writable, and otherwise to a
local output/entry.txt next to wherever the script is run from.
"""

import os

# The joke, polished: the escalator ex, the pause to compose itself,
# and the admission that an elevator never really moves on at all.
EXCUSE = (
    "Sorry, I stopped between floors — I spotted my ex, the escalator, "
    "gliding past on 6 and needed a moment to look like I'd moved on. "
    "I hadn't. I literally just go up and down."
)


def pick_output_path():
    """Prefer the grader's /output directory; fall back to ./output."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.txt")
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def main():
    path = pick_output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
