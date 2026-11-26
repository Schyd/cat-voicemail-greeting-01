#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes a single cat-voicemail greeting (max 120 characters) to
output/entry.txt. Python 3 standard library only, deterministic.
"""

import os

ENTRY = "You've reached Miso. I'm asleep on your laptop, so leave a message. If it's about the vet, hang up now."
# 103 characters — under the contest's 120-character hard limit.

assert len(ENTRY) <= 120, f"entry is {len(ENTRY)} characters, over the 120 limit"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
