#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Comedy notebook
---------------
Rejected candidates:
- "I replied in my head and assumed telepathy had a delivery receipt."
  Rejected: the replied-in-my-head angle is a well-worn cliche and was
  already used in a sibling bounty; the twist adds little.
- "My phone died, came back to life, and chose violence by showing me
  your message three days later."
  Rejected: phone-died excuses are generic, and "chose violence" is a
  borrowed meme phrase that dates the line.
- "I was waiting for the perfect moment, and the perfect moment kept
  rescheduling."
  Rejected: pleasant but abstract; no concrete scene to picture.
- "I opened it during a meeting and nodded so convincingly that I
  thought we had both moved on."
  Rejected: decent, but the meeting setting narrows who it lands with.

Chosen line wins because it is a small, believable physical scene --
hands full of groceries, answering out loud to the nearest object --
with a clean final twist: the keys become the only party to the
conversation, loyally keeping the secret. It stands alone, needs no
context, and the delay ("three days") quietly admits the crime.

Revisions:
- v1: initial draft.
- v2: tightened the line -- cut "both of my hands completely" to
  "both hands" and added "politely" so the keys read as complicit
  rather than merely present; the shorter setup makes the twist land
  faster in a pairwise read.
- v3: hardened validation -- reject links, handles, and file
  references (http/www./@///backslash/.txt/.py) per bounty rules,
  on top of the length, spacing, control-char, and single-sentence
  checks from v1.
"""

import os
import sys

LINE = (
    "Sorry, I read it with both hands full of groceries, answered "
    "out loud to my car keys, and they have been politely keeping "
    "your secret for three days."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Raise ValueError unless line satisfies the one-sentence gate."""
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(line) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain doubled spaces")
    for ch in line:
        if ch == "\t" or ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain tabs or control chars")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # Single sentence: exactly one terminal punctuation mark, at the end,
    # and no sentence terminators anywhere else.
    if line[-1] not in ".!?":
        raise ValueError("entry must end with sentence punctuation")
    if any(ch in ".!?" for ch in line[:-1]):
        raise ValueError("entry must be exactly one sentence")
    # Plain ASCII keeps the byte/char accounting unambiguous.
    line.encode("ascii")
    # Bounty rules: no links, handles, or file references in the line.
    lowered = line.lower()
    for forbidden in ("http", "www.", "@", "/", "\\", ".txt", ".py"):
        if forbidden in lowered:
            raise ValueError(f"entry must not contain {forbidden!r}")


def main() -> int:
    validate(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE + "\n":
        raise RuntimeError("read-back verification failed")
    print(LINE)
    print(f"chars: {len(LINE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
