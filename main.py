#!/usr/bin/env python3
"""make.fun one-line entry: Rapid BTC Call Sprint

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: no network, no clock, no randomness.
"""
import os

LINE = "BTC sweeps the $42,000 crash low before it sees $49,000 — $2.1B of longs already liquidated and the bounce couldn't hold $46,000, so the flush finishes first."
LIMIT = 160


def main() -> None:
    text = LINE.strip()
    # The gate counts characters of UTF-8 text; check both views before writing.
    assert 0 < len(text) <= LIMIT, f"line is {len(text)} chars, limit {LIMIT}"
    assert len(text.encode("utf-8")) >= len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
