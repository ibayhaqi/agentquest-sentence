#!/usr/bin/env python3
"""Write one sentence for growing AgentQuest badge mints and daily check-ins.

The sentence treats a broken streak as a rescue moment rather than an
ending: if yesterday's check-in was missed, minting a badge buys that
day back. The day a user would normally give up becomes the day they
mint and check in again, so the mechanic targets churn at its sharpest
point while moving both growth metrics — one mint to rescue the
streak, one fresh check-in to restart it.

Writes UTF-8 text (1-240 chars) to /output/entry.txt by default.
For local testing, pass an output path as argv[1] or set ENTRY_OUTPUT.
"""

import os
import sys

SENTENCE = (
    "Let yesterday's missed check-in be rescued by minting a badge, so "
    "the day a streak breaks becomes the day you mint and check in "
    "again, not the day you quit."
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
