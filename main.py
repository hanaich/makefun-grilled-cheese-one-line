#!/usr/bin/env python3
"""Write the one-line grilled cheese recipe to /output/entry.txt.

v2 push: mayo-Parmesan crust, three grated cheeses at 35g each
(sharp cheddar for flavour, Gruyere for nutty melt, mozzarella for
pull), steam lid, and a rack rest so the crust stays shattering.
"""

import os

ENTRY = (
    "Mayo-Parmesan 2 thick sourdough slices outside, fill 35g each "
    "grated sharp cheddar, Gruyere, mozzarella, grill low 3 min a side, "
    "lid on first 2, rest 1 min on a rack: shattering crust, endless pull."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one sentence, no trailing newline.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    assert not any(mark in ENTRY for mark in "!?;")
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
