#!/usr/bin/env python3
"""Entry for make.fun's "Bitcoin Next Friday: One Number, One Reason".

Writes one line — a single exact BTC/USD number for next Friday plus
the one reason behind it — to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output). The gate wants UTF-8 text of 1-160 characters.

The level is derived, not rounded: spot was $47,680.7 on 13 Dec 00:11Z
after the 10-11 Dec drop from $50,434 to $45,649. The 61.8% retracement
of that drop is 45,649 + 0.618 * (50,434 - 45,649) = $48,606, where
trapped sellers break even into the short-covering bounce.
"""

import os
import sys

LINE = (
    "$48,606 next Friday: the 61.8% retracement of the $50,434→$45,649 "
    "drop caps the short-covering bounce, where trapped sellers finally "
    "break even and sell."
)

MAX_CHARS = 160


def validate(text: str) -> None:
    if not text or text != text.strip():
        raise ValueError("line must be non-empty with no surrounding space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate allows {MAX_CHARS}")
    if "http" in text or "www." in text:
        raise ValueError("line must not contain links")
    if not text.startswith("$48,606"):
        raise ValueError("the call leads with its one exact number")


def main() -> int:
    validate(LINE)
    # One number, one reason: no range, no hedge.
    # The retracement arithmetic behind the call, exact to the dollar.
    assert round(45649 + 0.618 * (50434 - 45649)) == 48606
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    validate(written)
    if written != LINE:
        raise ValueError("read-back does not match the line")
    print(f"entry.txt ready: {len(written)} chars -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
