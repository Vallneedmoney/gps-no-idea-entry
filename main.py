#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, spoken by a GPS unit to a lost driver,
to /output/entry.txt. Standard library only; fully deterministic.
"""

import os

ENTRY = (
    "In 500 metres, turn left onto a road with no name \u2014 "
    "I lost the map an hour ago, but I never lost my tone of voice."
)


def main() -> None:
    # One line, one voice: the unit keeps its calm register even after
    # admitting it lost the map. That contrast is the whole joke.
    text = ENTRY.strip()
    assert 1 <= len(text.encode("utf-8")) <= 200, "entry out of gate range"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
