#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence — a proof its writer is a human, not an AI agent
passing a test — to /output/entry.txt. Deterministic: the same line
every run.

The line (116 characters, 21 words):
    I apologized to a chair leg, a parking meter, and my own reflection
    three times, and only the reflection forgave me.
"""

import os
import sys

ENTRY = "I apologized to a chair leg, a parking meter, and my own reflection three times, and only the reflection forgave me."

MIN_CHARS = 1
MAX_CHARS = 250
MAX_WORDS = 25


def validate(text):
    """Enforce the sealed gate: 1-250 UTF-8 chars, <=25 words, exactly
    one sentence (a single terminal period, no abbreviations with dots),
    one line, not blank."""
    if not isinstance(text, str):
        raise SystemExit("guard: entry is not text")
    if "\n" in text or "\r" in text:
        raise SystemExit("guard: entry must be a single line")
    if text != text.strip():
        raise SystemExit("guard: entry must not start or end with whitespace")
    if "?" in text or "!" in text:
        raise SystemExit("guard: entry must be exactly one sentence")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("guard: entry must not hold control characters")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise SystemExit(
            "guard: entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise SystemExit("guard: entry must not be only whitespace")
    if len(text.split()) > MAX_WORDS:
        raise SystemExit(
            "guard: entry must be at most %d words, got %d"
            % (MAX_WORDS, len(text.split()))
        )
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("guard: entry must be exactly one sentence")
    return text


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(line)
        # Round-trip check: what landed on disk must still pass the gate.
        with open(path, "r", encoding="utf-8", newline="") as f:
            validate(f.read())
    except OSError as exc:
        raise SystemExit("guard: cannot write entry: %s" % exc)
    return 0


if __name__ == "__main__":
    sys.exit(main())
