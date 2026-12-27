#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os

ENTRY = (
    "Spread 1 tsp mayo edge-to-edge outside 2 thick sourdough slices, "
    "fill with 50g each grated sharp cheddar and Gruyere, cook in a dry "
    "pan on low 4 min a side, lid on for the first 2, then rest 1 min."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one sentence, no trailing newline.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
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
