#!/usr/bin/env python3
"""Entry for 'The Worst Excuse for Replying k to a Three-Paragraph Message'.

Writes a single one-line excuse to entry.txt in the output directory.
Pure standard library, deterministic, no network.
"""

import os

ENTRY = (
    "I typed a heartfelt reply to all three paragraphs, then my toddler "
    "grabbed my phone, deleted everything except k, and hit send with "
    "the cold confidence of a landlord changing the locks."
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
