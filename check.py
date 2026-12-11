"""Six claims about the FairBots of `tumblr-posts/one-proof-system.md`, decided.

    $ uv run check.py /path/to/decide-provability

`noting` is the post's bot, read literally, and `lesswrong` the bot of the LessWrong post. Bot 1
searches the proofs of one box and bot 2 those of another. With one order of proofs both boxes
are `□`. With two they are `□₁` and `□₂`, which prove the same of the bots: `□₁X ↔ □₂X`. What
the bots are is true, and provable in each system. A system is sound if `□X → X`.
"""

import sys

from rtableau import Decider

ABOUT = ["C₁", "C₂", "D₁", "D₂", "⊥"]


def noting(me, you, mine, yours):
    defect = f"{mine}D{you} ≺ {mine}C{you} ∧ {mine}D{you} ≺ {mine}D{me}"
    return [f"D{me} ↔ {defect}", f"C{me} ↔ {mine}C{you} ∧ ¬({defect})"]


def lesswrong(me, you, mine, yours):
    cooperate, defect = f"{mine}{yours}C{you}", f"{mine}({yours}D{you} ≺ {yours}D{me})"
    return [f"C{me} ↔ {cooperate} ≼ {defect}", f"D{me} ↔ {defect} ≺ {cooperate}"]


def game(bot, one, two):
    same = [f"{one}{x} ↔ {two}{x}" for x in ABOUT if one != two]
    return bot("₁", "₂", one, two) + bot("₂", "₁", two, one) + same


ONE, TWO = ("□", "□"), ("□₁", "□₂")
# Frames for countermodels: two inconsistent worlds, and worlds of two systems, one deep and two.
PAIR, SYSTEMS = "{ sees := [{}, {}] }", "{ sees := [{ system := 1 }, { system := 2 }] }"
DEEP = SYSTEMS.replace(" }", f", sees := {SYSTEMS[10:-2]} }}", 2)

# The bot, its boxes, what is assumed, the claim, and the frame of a countermodel if it has one.
CLAIMS = [
    (noting, ONE, "", "¬(D₁ ∧ D₂)", None),
    (noting, ONE, "sound", "C₁ ∧ C₂", PAIR),
    (lesswrong, ONE, "consistent", "¬(D₁ ∧ D₂)", None),
    (lesswrong, ONE, "consistent", "C₁ ∧ C₂", None),
    (noting, TWO, "sound", "¬(D₁ ∧ D₂)", SYSTEMS),
    (lesswrong, TWO, "sound", "¬(D₁ ∧ D₂)", DEEP),
]

with Decider(sys.argv[1], timeout=None) as d:
    for bot, boxes, assumed, claim, frame in CLAIMS:
        given = {"": "⊤", "consistent": f"¬{boxes[0]}⊥",
                 "sound": " ∧ ".join(f"({box}{x} → {x})" for box in set(boxes) for x in ABOUT)}[assumed]
        argument = d.argument(game(bot, *boxes), f"{given} → {claim}")
        if frame:   # the tableau is too large: a model of the negation, on a frame
            found = "not a theorem" if d.model_on(f"¬({argument})", frame) else "undecided"
        else:
            found = "a theorem" if d.closed(argument) else "not a theorem"
        print(f"{bot.__name__}, {'one order' if boxes == ONE else 'two orders'}, {assumed or 'always'}: {claim} is {found}")
