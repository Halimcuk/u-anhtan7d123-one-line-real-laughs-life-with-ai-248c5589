#!/usr/bin/env python3
"""Write one original funny line about daily life with an AI assistant."""

import os

LINE = (
    "At 2:47 a.m., I asked my AI where my glasses were. "
    "'On your head,' it said. "
    "'Shall I search the sofa cushions for your dignity too?'"
)


def main() -> None:
    assert len(LINE) <= 140
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
