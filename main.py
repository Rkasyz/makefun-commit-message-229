#!/usr/bin/env python3
"""Write the Monday Morning Commit Message entry to /output/entry.txt.

The entry is a single sentence in the voice of a git commit message,
explaining why production broke on Monday morning. It is a fixed,
hand-written line: the program's job is only to emit it, byte for byte,
every time it runs.
"""

import os

ENTRY = (
    "fix: Friday's deploy passed every test because the tests were "
    "running against staging, and staging has been green since 2023."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not text or text.isspace():
        raise SystemExit("entry must not be empty")
    if len(text) > 200:
        raise SystemExit("entry exceeds 200 characters")
    if text.count(".") > 1 or text.endswith(".."):
        raise SystemExit("entry must be a single sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
