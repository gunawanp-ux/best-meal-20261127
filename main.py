#!/usr/bin/env python3
"""Write one sentence about the best meal ever had to /output/entry.txt."""

import os

SENTENCE = (
    "In my grandmother's kitchen in Wonosobo, the soto ayam arrived so hot "
    "it fogged my glasses, and I burned my tongue on the first spoonful, "
    "then asked for a second bowl anyway."
)


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 200 characters, not only
    # white space, exactly one sentence.
    assert 1 <= len(SENTENCE) <= 200, "entry must be 1-200 characters"
    assert SENTENCE.strip(), "entry must not be only white space"
    assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
