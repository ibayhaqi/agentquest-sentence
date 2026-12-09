#!/usr/bin/env python3
"""Write one sentence for growing AgentQuest badge mints and daily check-ins.

The sentence proposes a badge that visibly fades on any day its holder
skips check-in, with minting as the way to restore its brightness. That
turns minting into a repeatable repair action and daily check-in into
the maintenance that keeps the badge bright, so one mechanic moves
both growth metrics at once.

Writes UTF-8 text (1-240 chars) to /output/entry.txt by default.
For local testing, pass an output path as argv[1] or set ENTRY_OUTPUT.
"""

import os
import sys

SENTENCE = (
    "Let a badge fade each day its holder skips check-in, and let minting "
    "restore it, so holders mint to repair it and check in daily to keep "
    "it bright."
)


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
