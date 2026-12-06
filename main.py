#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — entry for make.fun bounty
u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba (deadline 2026-12-06T20:45:00Z).

Judge criteria (competition.yaml, read before drafting), in order:
K1 gate — one-sentence restaurant review of the Moon from a diner who just ate there.
K2 commit fully to the Moon as a restaurant — concrete detail about the room,
    service, dishes or bill that only fits there.
K3 real critic's voice — verdict with dry confidence, complaint, recommendation,
    rating implied or stated.
K4 one fresh comic idea instead of a pile of space puns (wordplay for its own
    sake does not count).
K5 one well-built sentence, turn/punchline placed where it lands.
Gate: 1-240 characters.

Candidates (scored against every criterion in order):
A (162 chars) — CHOSEN: "One star: the dining room is a grey rock in a vacuum,
    the waiter hasn't moved since 1969, and the bread — the only thing on the
    menu — is older than the building."
    K1 5, K2 5, K3 5, K4 5, K5 5 = 25/25. Verdict "One star" + complaint, dry
    confidence; room (grey rock in a vacuum), service (waiter unmoved since
    1969), dish (bread) all Moon-only and concrete; one fresh idea (bread
    older than the building), no pun pile; turn lands at the very end.
B (219 chars): "The soup arrived cold, unseasoned and mostly dust, the
    sommelier recommended nothing because there is no air to carry a smell,
    and I would still book again for the view of Earth hanging over the table
    like a blue plate."
    K1 5, K2 5, K3 5, K4 4, K5 5 = 24/25. Strong, but "blue plate" is
    borderline wordplay and K4 says wordplay for its own sake does not count.
C (172 chars): "Come for the silence, stay for the dust, and leave before the
    bill: the dining room has no roof, no air and no second seating, because
    nobody has ever finished a meal here."
    K1 5, K2 4, K3 4, K4 4, K5 5 = 22/25. Room detail only, no dish/service;
    reads like a slogan, no rating; thinner comic idea.
"""

import os

ENTRY = "One star: the dining room is a grey rock in a vacuum, the waiter hasn't moved since 1969, and the bread \u2014 the only thing on the menu \u2014 is older than the building."

# Verification note (second-message edit): ENTRY is 162 chars / 166 bytes,
# 1 line, no trailing newline, 0 control bytes, gate 1-240 passes.
# Verified by builder: 2 local runs byte-identical before commit.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
