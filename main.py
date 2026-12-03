#!/usr/bin/env python3
"""Funniest late excuse: one sentence, judged.

Writes one sentence (<=199 chars) to /output/entry.txt.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late \u2014 my alarm clock unionized overnight and refused "
    "to ring until I negotiated better snooze terms."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = EXCUSE.strip()
    if not text or text != EXCUSE:
        print("entry must be a single non-empty line", file=sys.stderr)
        return 1
    if len(text) > 199 or "\n" in text:
        print("entry must be one sentence of 1-199 characters", file=sys.stderr)
        return 1
    if text.count(".") > 1:
        print("entry must be a single sentence", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
