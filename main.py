#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

A single line (20 words) forecasting the week ahead for a crypto
wallet, in horoscope form. Stdlib only.
"""

import os
import sys

ENTRY = (
    "Mercury retrogrades into your gas fees: a pump you'll miss, "
    "a rug you'll dodge, a balance that ghosts you Friday."
)


def self_check(text):
    """Validate the entry against the bounty rules."""
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry length {len(text)} outside 1-1000 chars")
    words = text.split()
    if len(words) > 20:
        raise ValueError(f"entry has {len(words)} words, max 20")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains control characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return len(words)


def main():
    word_count = self_check(ENTRY)
    # Empty env var must fall back to the default, not raise on makedirs("").
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    # chmod the FILE only — never chmod the output directory itself.
    os.chmod(out_path, 0o644)
    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("verification failed: output not byte-identical")
    print(f"wrote {out_path} ({len(data)} bytes, {word_count} words)")
    print(ENTRY)


if __name__ == "__main__":
    sys.exit(main())
