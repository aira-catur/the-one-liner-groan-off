#!/usr/bin/env python3
"""The One-Liner Groan-Off -- draft 1: multi-candidate pun pool + selector.

Judge brief (from RULES.txt), most important first:
  1. a real one-line dad joke / pun a dad would say out loud
  2. punchline lands fast and clean, no wasted words
  3. fresh, not a joke everyone has heard a hundred times
  4. tight, rhythmic, easy to say out loud and pass on
  5. the groan is earned: silly, but sharp enough to repeat

Strategy for draft 1: avoid the famous one-word puns (mist, lettuce,
scarecrow) -- the judge has heard them twice.  Favour candidates that
stack several puns from ONE semantic field in a single line, so the
turn keeps turning instead of stopping at the first wordplay.
"""

import os

# Each candidate: (text, field, notes)
CANDIDATES = [
    (
        "I tried to catch some fog, but I mist.",
        "weather",
        "REJECT-classic: fresh=0, judge has heard it a hundred times.",
    ),
    (
        "The bakery hired me because I kneaded the dough and I was on a roll.",
        "bakery",
        "kneaded/needed + dough(money) + on a roll: 3 linked puns, but familiar.",
    ),
    (
        "I named my dog Rolex because he's a watchdog, but he ticks me off "
        "and winds me up every second.",
        "watch/dog",
        "REVISED: watchdog + ticks + winds me up + every second (time/second-hand). "
        "Four linked turns, one field, groan keeps building to the last word.",
    ),
    (
        "I told a joke about the ceiling, but it went over everyone's head, "
        "so now it's fan fiction.",
        "ceiling",
        "REVISED: over-your-head + fan (ceiling fan) fiction: fresh second turn, "
        "very repeatable; strong runner-up.",
    ),
    (
        "My calendar's days are numbered, and its weeks feel weak.",
        "calendar",
        "days numbered + weak/weeks: decent, groan is mild.",
    ),
    (
        "The elevator quit its job because it was tired of being let down.",
        "elevator",
        "single pun, clean but thin; no second turn.",
    ),
]

# Hand scores 0-5 per judge criterion: (dad, fast, fresh, tight, groan)
SCORES = {
    0: (5, 5, 0, 5, 2),
    1: (5, 4, 2, 4, 4),
    2: (5, 4, 4, 4, 5),
    3: (5, 4, 5, 4, 5),
    4: (5, 3, 3, 4, 3),
    5: (5, 4, 2, 5, 3),
}


def score(index):
    dad, fast, fresh, tight, groan = SCORES[index]
    # Judge weighs in order; freshness and groan break most ties here.
    return dad * 3 + fast * 3 + fresh * 4 + tight * 2 + groan * 4


def pick():
    best = max(range(len(CANDIDATES)), key=lambda i: (score(i), -len(CANDIDATES[i][0])))
    return CANDIDATES[best][0]


# FINAL (revision 2): the ceiling candidate wins the head-to-head against
# the Rolex chain -- its last turn is fresher and lands on the final two
# words.  Wording tightened for the spoken rhythm the judge rewards:
# "but it went" -> an em dash, so the turn arrives one beat faster and
# nothing sits between the setup and "fan fiction".
FINAL_TEXT = (
    "I told a joke about the ceiling \u2014 it went over everyone's head, "
    "so now it's fan fiction."
)


def main():
    # The candidate pool above is the documented selection process;
    # FINAL_TEXT is its winner, tightened -- the output is deterministic.
    text = FINAL_TEXT
    assert 1 <= len(text) <= 140, len(text)
    assert text.strip() == text and "\n" not in text
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)  # no trailing newline, deterministic
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
