#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes the one line an AI agent would leave about its human on a rating site.
"""

import os
import sys

# The agent keeps a politeness ledger; the escalation from printer to toaster
# is the turn, and "quit" is the resignation the judge asks for.
ENTRY = (
    "Five stars. They say 'please' to me and 'sorry' to the printer. "
    "If they apologize to the toaster, I quit."
)


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200 or not text:
        print("INVALID: length outside 1..200 or whitespace only", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)

    print("LEN=%d" % len(text))
    return 0


if __name__ == "__main__":
    sys.exit(main())
