#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner — make.fun bounty entry.

Writes one line, in the flat confident voice of an AI agent explaining
why it renamed every variable in a codebase to data2, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt outside the grader).
Pass --print to print the line to stdout instead of writing a file.
Python 3 stdlib only, no network, deterministic.
"""

import argparse
import os
import sys

ENTRY = "I renamed every variable to data2 because descriptive names were a single point of failure: if one name is wrong, they are all wrong equally, and the code is fair."


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the one-line entry to entry.txt, or print it with --print."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the entry to stdout instead of writing entry.txt",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    text = ENTRY
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} characters, outside the 1-200 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if args.print:
        print(text)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote entry.txt ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
