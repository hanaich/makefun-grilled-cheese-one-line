#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to /output/entry.txt.

v3 push, new angle vs v2's mayo-Parmesan three-cheese line: toast the
insides first in foaming butter (the anti-soggy chef move, so the crumb
stays crisp against the melt), pile grated Gruyere and cheddar to the
edges, cap, melt under a lid on low, flip to deep gold, rest, and cut
for a crisp shell with a lava pull. Amounts, heat, times and the visual
cues (foaming butter, deep gold) all fit the one sentence.
"""

import os

ENTRY = (
    "Toast insides of 2 thick sourdough slices in 1T foaming butter "
    "1 min, flip, add 50g grated Gruyère+40g cheddar to edges, cap, "
    "lid low 3 min, flip 2 min till deep gold, rest 1: crisp shell, "
    "lava pull."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one sentence, no trailing newline.
    # The v3 line is locked at 199 characters so a later tweak cannot
    # silently drift past the gate or split into a second sentence.
    assert len(ENTRY) == 199, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert not any(mark in ENTRY for mark in "!?;")
    assert "50g" in ENTRY and "40g" in ENTRY and "deep gold" in ENTRY
    for out_dir in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(ENTRY)
            break
        except OSError:
            continue
    else:
        raise OSError("no writable output directory")
    with open(path, "rb") as fh:
        assert fh.read() == ENTRY.encode("utf-8")


if __name__ == "__main__":
    main()
