#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes exactly one line — a deadpan excuse for being late — to
/output/entry.txt. Deterministic: the line is a literal in this
file, no network, no randomness, no reads from outside the
repository.

Drafts considered (one small polite act installs the narrator in
an unwanted role they cannot politely exit, one concrete detail):
1. Held a door for a man in a suit and became the treasurer of
   his book club — funny, but "book club" is soft; the role
   needs real social weight so leaving feels impossible.
2. Stepped aside for a funeral procession at 8:40 and ended up
   reading the eulogy — strong trap, but a eulogy needs a death
   the reader must process; a wedding is lighter and faster.
3. Held the elevator for a bride at 8:12 and was handed the
   rings — one polite second, then a job with witnesses. The
   rings are the concrete object: once they are in your pocket,
   you cannot leave. Chosen.

Revision: the first draft ended "leaving my own wedding felt
rude", which makes the narrator the groom — but a bride handing
a stranger the rings makes him the best man, and the joke is
the role, not the marriage. Rewrote the ending to name the role
and its trap ("the best man does not walk out mid-vows"), so
the punchline is the last five words and the excuse stays
deadpan: he is not claiming a wedding, he is reporting a duty.

Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
not only whitespace. The program checks its own line before
writing and never chmods/rmtrees/renames /output itself (the
grader runs as uid 65534 on a root-owned /output mount).
"""

import os

ENTRY = (
    "Sorry I'm late — I held the elevator for a bride at 8:12, "
    "she handed me the rings, and the best man does not walk out mid-vows."
)


def main() -> None:
    text = ENTRY
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")  # must be valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
