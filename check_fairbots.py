"""Generates sentences about the FairBots of `tumblr-posts/one-proof-system.md` and has
decide-provability say which are theorems.

    $ uv run check_fairbots.py /path/to/decide-provability

The decider must be on the branch `claude/zealous-dijkstra-s7jz75`, which has boxes of several
systems, as the wrapper that `pyproject.toml` asks for is.

Two bots, each of which searches the proofs of one system, in one order:

  * `noting`, the post read literally. Of each proof: if it proves that you cooperate, I
    cooperate; if it proves that I defect, I note never to defect; if it proves that you
    defect, I defect, unless I have noted not to.

        D₁ ↔ □D₂ ≺ □C₂ ∧ □D₂ ≺ □D₁          C₁ ↔ □C₂ ∧ ¬(□D₂ ≺ □C₂ ∧ □D₂ ≺ □D₁)

  * `lesswrong`, the bot of the LessWrong post, as wrap-provability's README has it: it
    searches for a proof of "there is a proof that you cooperate" and one of "your defection
    is proved before mine", and does what the first it finds says.

        C₁ ↔ □□C₂ ≼ □(□D₂ ≺ □D₁)            D₁ ↔ □(□D₂ ≺ □D₁) ≺ □□C₂

    With two boxes the outer ones are the bot's own, of the proofs it searches, and the inner
    ones the opponent's: `C₁ ↔ □₁□₂C₂ ≼ □₁(□₂D₂ ≺ □₂D₁)`.

Three settings for two such bots playing each other:

  * `one order`: both search the proofs of one system in one order, so both have `□`.
  * `two orders`: bot 1 has `□₁` and bot 2 has `□₂`, two orders of the proofs of one system:
    `□₁X ↔ □₂X` is a premise for each sentence `X` that either searches for, each letter and
    `⊥`. That is all the logic is told of the systems being one, so a theorem here is a
    theorem of two orders, and a countermodel need not be one of two orders.
  * `two systems`: `□₁` and `□₂` with nothing assumed, but what the decider assumes of any two.

A claim is an outcome under an assumption: nothing, that each system is consistent, or that
each is sound about what the bots search for (`□X → X`). What the bots are is taken to be
true, and provable in each system. A claim whose tableau doesn't close gets a countermodel; one
whose tableau is too large is tried in the countermodels of the other claims, then gets a
search for a countermodel on small frames, and on frames where the two systems see the same,
and failing that a chain of lemmas.
"""

import argparse
import itertools

from rtableau import Decider

ME, YOU = "₁", "₂"


def noting(me, you, box, theirs):
    """The post's bot `me` against `you`, searching the proofs of `box`: its definition, and
    the sentences it searches for proofs of. It has nothing to say of `theirs`, the box of
    the proofs that `you` searches."""
    C, D, Cy, Dy = f"C{me}", f"D{me}", f"C{you}", f"D{you}"
    defect = f"{box}{Dy} ≺ {box}{Cy} ∧ {box}{Dy} ≺ {box}{D}"
    return [f"{D} ↔ {defect}", f"{C} ↔ {box}{Cy} ∧ ¬({defect})"], [Cy, Dy, D]


def lesswrong(me, you, box, theirs):
    """The LessWrong bot `me` against `you`, searching the proofs of `box` for sentences about
    the proofs of `theirs`, which `you` searches: the inner boxes are the opponent's."""
    C, D, Cy, Dy = f"C{me}", f"D{me}", f"C{you}", f"D{you}"
    cooperate, defect = f"{theirs}{Cy}", f"({theirs}{Dy} ≺ {theirs}{D})"
    return ([f"{C} ↔ {box}{cooperate} ≼ {box}{defect}", f"{D} ↔ {box}{defect} ≺ {box}{cooperate}"],
            [cooperate, defect])


BOTS = {"noting": noting, "lesswrong": lesswrong}
LETTERS = [f"C{ME}", f"C{YOU}", f"D{ME}", f"D{YOU}"]


def game(bot, setting):
    """Two of `bot` against each other in `setting`: the premises, the boxes, and the sentences
    `X` of which consistency and soundness are assumed."""
    boxes = ["□"] if setting == "one order" else ["□₁", "□₂"]
    mine, searched1 = bot(ME, YOU, boxes[0], boxes[-1])
    yours, searched2 = bot(YOU, ME, boxes[-1], boxes[0])
    about = list(dict.fromkeys(LETTERS + searched1 + searched2 + ["⊥"]))
    bridges = [f"□₁{x} ↔ □₂{x}" for x in about] if setting == "two orders" else []
    return mine + yours + bridges, boxes, about


def against(bot, opponent):
    """`bot` against a bot that always cooperates or always defects, in one system."""
    mine, searched = bot(ME, YOU, "□", "□")
    theirs = {"CooperateBot": [f"C{YOU} ↔ ⊤", f"D{YOU} ↔ ⊥"], "DefectBot": [f"C{YOU} ↔ ⊥", f"D{YOU} ↔ ⊤"]}[opponent]
    return mine + theirs, ["□"], list(dict.fromkeys(LETTERS + searched + ["⊥"]))


def assumptions(boxes, about):
    """The assumptions a claim is made under, by name."""
    return {"": None,
            "consistent": " ∧ ".join(f"¬{box}⊥" for box in boxes),
            "sound": " ∧ ".join(f"({box}{x} → {x})" for box in boxes for x in about)}


def sentence(premises, boxes, assumption, outcome):
    """The sentence to decide: the premises true, and provable in each system, then the
    assumption, give the outcome."""
    conjunction = " ∧ ".join(f"({p})" for p in premises)
    given = f"⊡({conjunction})" if boxes == ["□"] else " ∧ ".join([f"({conjunction})"] + [f"{box}({conjunction})" for box in boxes])
    claim = f"({assumption}) → ({outcome})" if assumption else f"({outcome})"
    return f"{given} → {claim}"


def _forests(systems, n):
    """The forests of `n` worlds, each of one of `systems`: sorted tuples of pairs, a world's
    system and the forest below it."""
    if n == 0:
        return [()]
    found = set()
    for first in range(1, n + 1):
        for below in _forests(systems, first - 1):
            for rest in _forests(systems, n - first):
                for system in systems:
                    found.add(tuple(sorted(((system, below),) + rest)))
    return sorted(found)


def frames(systems, worlds):
    """Frames of at most `worlds` worlds below the first, each of one of `systems`, as Lean
    terms, the smaller first."""
    def term(forest):
        return "[" + ", ".join("{ " + ", ".join(([f"system := {s}"] if s else []) + ([f"sees := {term(b)}"] if b else [])) + " }" for s, b in forest) + "]"

    for n in range(worlds + 1):
        for forest in _forests(systems, n):
            yield "{ sees := " + term(forest) + " }" if forest else "{}"


def doubled(worlds):
    """Frames for two orders of one system's proofs: a frame of one system, of at most `worlds`
    worlds below the first, with each world below the first there twice, once for each
    system, so that the two systems see the same. The smaller first."""
    def double(forest):
        return "[" + ", ".join("{ " + f"system := {system}" + (f", sees := {double(below)}" if below else "") + " }"
                               for _, below in forest for system in (1, 2)) + "]"

    for n in range(1, worlds + 1):
        for forest in _forests([0], n):
            yield "{ sees := " + double(forest) + " }"


def chains(premises, boxes, outcome, assumption):
    """Chains of lemmas to try for cooperation, where the tableau is too large: that a bot's
    cooperation is provable to the other if it cooperates, that both cooperate if each system
    proves that it proves they do and is consistent, and then the claim, which is Löb's
    theorem from those."""
    both = f"C{ME} ∧ C{YOU}"
    if outcome != both or not assumption:
        return
    persist = [f"{letter} → {box}{letter}" for letter in LETTERS[:2] for box in boxes]
    for depth in (1, 2):
        main = f"({' ∧ '.join(box * depth + f'({both})' for box in boxes)} ∧ {assumption}) → ({both})"
        lemmas = [(premises, main)] + [(premises, p) for p in persist]
        yield lemmas + [([main] + persist, f"({assumption}) → ({outcome})")]


def decide(d, quick, premises, boxes, assumption, outcome, worlds, known):
    """The verdict on a claim, and what shows it: a countermodel, or a chain of lemmas. `d`
    builds the tableau and searches the larger frames, and `quick` does the rest, with less
    time for each thing. `known` are
    countermodels to other claims about the same bots, which are tried on this one before a
    frame is searched."""
    s = sentence(premises, boxes, assumption, outcome)
    try:
        if d.closed(s):
            return "theorem", None
        return "NOT a theorem", d.models_lean(s)[0]
    except TimeoutError:
        pass
    for model in known:
        if not quick.satisfied(s, model):
            return "NOT a theorem (a countermodel to another claim)", model
    systems = [0] if boxes == ["□"] else [1, 2]
    for frame in frames(systems, worlds):
        try:
            if model := quick.model_on(f"¬({s})", frame):
                return "NOT a theorem (model found on a frame)", model
        except TimeoutError:
            pass
    for frame in doubled(2) if len(boxes) == 2 else []:
        try:
            if model := d.model_on(f"¬({s})", frame):
                return "NOT a theorem (model found on a frame)", model
        except TimeoutError:
            pass
    conclusion = f"({assumption}) → ({outcome})" if assumption else outcome
    for chain in chains(premises, boxes, outcome, assumption):
        try:
            if quick.proved(premises, conclusion, chain):
                return "theorem (by a chain of lemmas)", "\n".join(shown for _, shown in chain)
        except TimeoutError:
            pass
    return "UNDECIDED: tableau too large, no small countermodel, no chain", None


OUTCOMES = {
    "never both cooperate and defect": f"¬(C{ME} ∧ D{ME})",
    "no mutual defection": f"¬(D{ME} ∧ D{YOU})",
    "bot 1 is not exploited": f"¬(C{ME} ∧ D{YOU})",
    "bot 1 doesn't defect": f"¬D{ME}",
    "bot 2 doesn't defect": f"¬D{YOU}",
    "one cooperates iff the other does": f"C{ME} ↔ C{YOU}",
    "mutual cooperation": f"C{ME} ∧ C{YOU}",
}
SOLO = {"CooperateBot": {"cooperates": f"C{ME}", "doesn't defect": f"¬D{ME}"},
        "DefectBot": {"defects": f"D{ME}", "doesn't cooperate": f"¬C{ME}"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("decider", help="a checkout of decide-provability, on claude/zealous-dijkstra-s7jz75")
    parser.add_argument("--timeout", type=float, default=20, help="seconds for each tableau, and each larger frame (default 20)")
    parser.add_argument("--quick", type=float, default=2, help="seconds for each small frame, and each lemma (default 2)")
    parser.add_argument("--worlds", type=int, default=3, help="most worlds below the first in the frames searched (default 3)")
    parser.add_argument("--models", action="store_true", help="print the countermodels and chains")
    args = parser.parse_args()

    with Decider(args.decider, timeout=args.timeout) as d, Decider(args.decider, timeout=args.quick) as quick:
        def report(title, premises, boxes, about, outcomes):
            print(f"\n## {title}\n")
            for premise in premises:
                print(f"    {premise}")
            print()
            known = []
            for name, outcome in outcomes.items():
                proved = False   # under a weaker assumption, so under the stronger ones too
                for assumed, assumption in assumptions(boxes, about).items():
                    if proved:
                        verdict, shown = "theorem (it is one with less assumed)", None
                    else:
                        verdict, shown = decide(d, quick, premises, boxes, assumption, outcome, args.worlds, known)
                    proved = verdict.startswith("theorem")
                    if verdict.startswith("NOT") and shown not in known:
                        known.append(shown)
                    print(f"- {name}{', if ' + assumed if assumed else ''}:  {assumed + ' → ' if assumed else ''}{outcome}  —  {verdict}", flush=True)
                    if shown and args.models:
                        print("\n" + "\n".join("      " + line for line in shown.split("\n")) + "\n")

        for bot_name, bot in BOTS.items():
            for setting in ("one order", "two orders", "two systems"):
                report(f"{bot_name} against itself, {setting}", *game(bot, setting), OUTCOMES)
            for opponent, outcomes in SOLO.items():
                report(f"{bot_name} against {opponent}", *against(bot, opponent), outcomes)


if __name__ == "__main__":
    main()
