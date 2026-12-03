#!/usr/bin/env python3
"""Write one late-for-work excuse to /output/entry.txt.

Stdlib only. The output directory comes from MAKEFUN_OUTPUT_DIR or
OUTPUT_DIR when set, otherwise the absolute /output directory the
competition brief names. The entry is a single line of 1-120
characters, written with no trailing newline so the gate counts
exactly the line itself.
"""

import os

ENTRY = "Sorry I'm late, my Roomba unionised, barricaded the hallway, and is demanding better working conditions."

OUTPUT_FILENAME = "entry.txt"


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError(f"entry is {len(text)} characters, must be 1-120")
    if text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, OUTPUT_FILENAME), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
