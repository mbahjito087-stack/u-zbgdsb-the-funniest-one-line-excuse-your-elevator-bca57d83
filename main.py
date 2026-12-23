#!/usr/bin/env python3
"""Print one excuse from an elevator paused between floors.

The sentence is fixed, so every run produces identical output. It goes to
/output/entry.txt when that directory accepts writes; otherwise it lands in
an output folder beside this script.
"""

from pathlib import Path

EXCUSE = (
    "Sorry, we're paused between floors — my therapist said I need "
    "boundaries instead of rushing to meet everyone's expectations, "
    "so we're practicing being unreachable."
)


def destination() -> Path:
    grader_dir = Path("/output")
    try:
        grader_dir.mkdir(parents=True, exist_ok=True)
        marker = grader_dir / ".probe"
        marker.write_text("", encoding="utf-8")
        marker.unlink()
        return grader_dir / "entry.txt"
    except OSError:
        local_dir = Path(__file__).resolve().parent / "output"
        local_dir.mkdir(parents=True, exist_ok=True)
        return local_dir / "entry.txt"


def main() -> None:
    destination().write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
