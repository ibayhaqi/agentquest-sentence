#!/usr/bin/env python3
"""Checks for the AgentQuest entry program (no pytest needed)."""

import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run_and_read() -> str:
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "nested", "entry.txt")
        subprocess.run(
            [sys.executable, os.path.join(ROOT, "main.py"), out],
            check=True,
        )
        with open(out, "rb") as f:
            raw = f.read()
        return raw.decode("utf-8")  # raises if not valid UTF-8


def main() -> int:
    text = run_and_read()
    failures = []

    if not (1 <= len(text) <= 240):
        failures.append(f"length {len(text)} not in 1..240")

    stripped = text.strip()
    if stripped != text:
        failures.append("output has leading/trailing whitespace")

    # Single sentence: exactly one sentence-ending punctuation at the end.
    if not stripped.endswith((".", "!", "?")):
        failures.append("sentence does not end with . ! or ?")
    body = stripped[:-1]
    if any(ch in body for ch in ".!?"):
        failures.append("more than one sentence detected")

    if "\n" in text:
        failures.append("output contains a newline")

    for keyword in ("badge", "check-in"):
        if keyword not in text.lower():
            failures.append(f"missing keyword: {keyword}")

    if failures:
        for f in failures:
            print(f"FAIL: {f}")
        return 1
    print(f"PASS: {len(text)} chars, single sentence, UTF-8")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
