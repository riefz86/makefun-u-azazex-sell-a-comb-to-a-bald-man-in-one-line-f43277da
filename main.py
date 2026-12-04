#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line.

Writes one sales line (<= 199 chars) selling something absurd to the
person who needs it least, to /output/entry.txt. Stdlib only. The pitch
is the entry; the program just delivers it deterministically and
self-checks the gate (one line, 1-199 chars, not only whitespace) before
writing.

The pitch is built for the published judge brief: it reads like a real
offer (thing named, $9 price, a reason a buyer could act on), plays the
absurdity dead straight, lands the laugh in the last few words — and,
per the brief's originality rule, uses an unexpected pair (umbrella for
a fish) instead of retelling the comb and the bald man.
"""

import os
import sys

ENTRY = (
    "Umbrella, $9: keeps a fish dry in any weather \u2014 after a lifetime "
    "underwater, dry is the closest thing to a holiday."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def check_gate(text):
    """Mirror the house gate: 1-199 chars, one line, not only whitespace."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 199 limit" % len(text))
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry must be a single line")
    return True


def check_originality(text):
    """Refuse if the pitch reuses a pair already entered in the bounty.

    Known entries to avoid: the $3 comb guaranteed never to snag, that
    polishes a bald shine to a mirror finish; and the $.99 comb that
    polishes the shine you kept and glides like it owns your scalp.
    The judge brief rewards an unexpected product-person pair, not the
    comb and the bald man retold — so this entry sells an umbrella to
    a fish instead. Distinct pairs only.
    """
    lowered = text.lower()
    banned = ("comb", "bald", "scalp", "snag")
    for phrase in banned:
        if phrase in lowered:
            raise ValueError("entry reuses an existing premise: %r" % phrase)
    return True


def main():
    check_gate(ENTRY)
    check_originality(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Round-trip verification: read back what was written and re-check.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    check_gate(written)
    if written != ENTRY:
        raise ValueError("round-trip mismatch: written text differs")
    print("wrote %d chars to %s" % (len(written), OUTPUT_PATH))
    print(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
