#!/usr/bin/env python3
"""Write one funny excuse for wearing pajamas all day.

The entry is a single line of text. It is written to
/output/entry.txt when that location is available, which is
where the make.fun grader looks for it.
"""

import os

LINE = (
    "I did get dressed this morning, but my cat sat on my jeans, "
    "stared me down, and refused to move — these pajamas aren't "
    "laziness, they're a peace treaty."
)


def output_path():
    """Return where the entry should be written."""
    return "/output/entry.txt"


def write_entry(path):
    """Write the single line to path, creating its folder first."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    try:
        write_entry(output_path())
    except OSError:
        # Local run without a writable /output: keep the same
        # one-line result beside the script instead of crashing.
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        write_entry(local)
    print(LINE)


if __name__ == "__main__":
    main()
