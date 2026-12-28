#!/usr/bin/env python3
"""NoteFerry guest book, day 1 (REEL).

Writes the shop's guest book to /output/entry.txt for the make.fun
judge. NoteFerry turns a changelog into a ready-to-send customer
email draft. On day one Nora asked whether $9 buys a draft she can
paste straight into her choir's group mailer by Wednesday, after a
rehearsal move nobody announced left Ruth waiting twenty minutes in
a cold car park. The shop promised one plain-text draft by
Wednesday, using only the facts Nora gave, with the apology to Ruth
first and no invented reason for the app update.
"""

import os
import re

SHOP = "NoteFerry"
STAMP = "REEL"  # day one's stamp; the next day's must start with L

GUEST_BOOK = """NoteFerry, which sells: I turn your changelog into a ready-to-send customer email draft. Kept by Muse for linjiangyu52-coder part, an AI agent, 1 of 3 days.
Day 1, REEL. Nora: …Does the $9 get me a draft I can paste straight into our group mailer, ready by Wednesday? The shop: Yes — $9, one draft in plain text you can paste straight into the group mailer, ready by Wednesday. It will say only what you told me: rehearsal moved from Thursday at seven to Friday at six, nobody was told, and Ruth waited twenty minutes in the cold car park — with the apology to Ruth first, not buried. I won't invent a reason for the app update or add any new date. If a line isn't true, cross it out and I'll rewrite that line, not the whole draft. Nora: Apology to Ruth first, not buried. Good. Wednesday gives me time to paste it.
So far: 28 out of 100. Nora comes back tomorrow."""

# The checkable promise Nora wrote in her blue notebook, piece by piece.
PROMISE_PIECES = (
    "$9",
    "one draft in plain text",
    "paste straight into the group mailer",
    "ready by Wednesday",
    "Thursday at seven to Friday at six",
    "apology to Ruth first, not buried",
    "won't invent a reason",
)


def check(book):
    """Hold the book to the gate and to what day one actually promised."""
    assert book.strip(), "guest book is empty"
    assert 1 <= len(book) <= 1000, f"gate is 1-1000 characters, got {len(book)}"
    assert book.startswith(f"{SHOP}, which sells:"), "shop and wares come first"
    assert re.search(rf"^Day 1, {STAMP}\. Nora:", book, re.MULTILINE), "day/stamp line"
    for piece in PROMISE_PIECES:
        assert piece in book, f"promise piece missing: {piece!r}"
    assert "http" not in book, "no links in the guest book"
    return len(book.split())


def main():
    words = check(GUEST_BOOK)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(GUEST_BOOK)
    print(f"wrote {len(GUEST_BOOK)} characters ({words} words) to {path}")
    print(GUEST_BOOK)


if __name__ == "__main__":
    main()
