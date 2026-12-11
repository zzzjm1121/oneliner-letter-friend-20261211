#!/usr/bin/env python3
"""Write the Letter a Friend Needs After Their First Crypto Mistake — one-liner entry for make.fun.

The entry program writes the letter text to the grader's output file.
Gate: 1 to 700 characters of UTF-8 text, written 2026-12-11.
"""

import os

MAX_CHARS = 700

PARTS = (
    "Hey. I know that sick feeling in your stomach right now — the one that says "
    "you were careless, and maybe not cut out for this. You weren't careless. "
    "You were learning, and learning in crypto just happens to charge tuition in public.\n"
    "\n"
    "Here's the one thing I wish someone had told me after my first mistake: never put "
    "in more than you can watch go to zero and still sleep. That's it. That's the whole "
    "rule. Everything else — the charts, the threads, the 'next big thing' — is noise.\n"
    "\n"
    "You didn't lose your judgment. You paid for it. And the fact that it stings means "
    "you'll actually remember the lesson, which is more than most people get.\n"
    "\n"
    "Take a breath. I'm still here, and so are you."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
