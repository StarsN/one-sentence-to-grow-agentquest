#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence -- to the text file the
harness grades: /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when the harness sets it).

The sentence is the entry: a concrete, buildable idea for more badge
mints and more daily check-ins, clear on one reading.
"""

import os
import sys

SENTENCE = (
    "Give each new badge holder a seven-day streak starter: a rare frame "
    "on day three and a bonus mint on day seven, so the first week always "
    "ends in a visible reward."
)


def main() -> int:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 240
    # characters, not only white space. Fail loudly here rather than
    # ship an invalid entry.
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240 or not text:
        print("sentence fails the 1-240 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
