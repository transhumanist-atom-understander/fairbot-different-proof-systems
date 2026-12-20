# FairBots that search proofs in different orders


<!-- README.md is rendered from README.qmd: edit that, not this. -->

[The post](tumblr-posts/one-proof-system.md) defines a FairBot and notes
that two of them can’t defect on each other *as long as they search
proofs in the same order*. Here
[decide-provability](https://github.com/transhumanist-atom-understander/decide-provability),
through [its Python
wrapper](https://github.com/transhumanist-atom-understander/wrap-provability),
decides ten claims about that bot and about the bot of [the LessWrong
post](https://www.lesswrong.com/posts/4Ehdscv6z9avpkmQy/cooperation-with-simultaneous-proof-search),
with one order of proofs and with two. Then it is asked why: [why two of
the post’s bot need not
cooperate](#why-two-of-noting-need-not-cooperate), by a countermodel and
by what would mend it, and [why two of the LessWrong bot
do](#why-two-of-lesswrong-cooperate), by lemmas.

## The bots

`noting` is the post’s bot, read literally, and `lesswrong` the bot of
the LessWrong post. Bot 1 searches the proofs of one box, `mine`, and
bot 2 those of another, `yours`. `C₁` says that bot 1 cooperates and
`D₁` that it defects, and `□A ≺ □B` that a proof of `A` is found before
any of `B`.

``` python
def noting(me, you, mine, yours):
    defect = f"{mine}D{you} ≺ {mine}C{you} ∧ {mine}D{you} ≺ {mine}D{me}"
    return [f"D{me} ↔ {defect}", f"C{me} ↔ {mine}C{you} ∧ ¬({defect})"]


def lesswrong(me, you, mine, yours):
    cooperate, defect = f"{mine}{yours}C{you}", f"{mine}({yours}D{you} ≺ {yours}D{me})"
    return [f"C{me} ↔ {cooperate} ≼ {defect}", f"D{me} ↔ {defect} ≺ {cooperate}"]
```

With one order of proofs both boxes are `□`. With two they are `□₁` and
`□₂`, which prove the same of the bots: `□₁X ↔ □₂X`. What the bots are
is true, and provable in each system.

``` python
ABOUT = ["C₁", "C₂", "D₁", "D₂", "⊥"]
ONE, TWO = ("□", "□"), ("□₁", "□₂")


def game(bot, one, two):
    same = [f"{one}{x} ↔ {two}{x}" for x in ABOUT if one != two]
    return bot("₁", "₂", one, two) + bot("₂", "₁", two, one) + same
```

Two of `noting`, with one order:

    D₁ ↔ □D₂ ≺ □C₂ ∧ □D₂ ≺ □D₁
    C₁ ↔ □C₂ ∧ ¬(□D₂ ≺ □C₂ ∧ □D₂ ≺ □D₁)
    D₂ ↔ □D₁ ≺ □C₁ ∧ □D₁ ≺ □D₂
    C₂ ↔ □C₁ ∧ ¬(□D₁ ≺ □C₁ ∧ □D₁ ≺ □D₂)

Two of `lesswrong`, with one order:

    C₁ ↔ □□C₂ ≼ □(□D₂ ≺ □D₁)
    D₁ ↔ □(□D₂ ≺ □D₁) ≺ □□C₂
    C₂ ↔ □□C₁ ≼ □(□D₁ ≺ □D₂)
    D₂ ↔ □(□D₁ ≺ □D₂) ≺ □□C₁

Two of `noting`, with two orders:

    D₁ ↔ □₁D₂ ≺ □₁C₂ ∧ □₁D₂ ≺ □₁D₁
    C₁ ↔ □₁C₂ ∧ ¬(□₁D₂ ≺ □₁C₂ ∧ □₁D₂ ≺ □₁D₁)
    D₂ ↔ □₂D₁ ≺ □₂C₁ ∧ □₂D₁ ≺ □₂D₂
    C₂ ↔ □₂C₁ ∧ ¬(□₂D₁ ≺ □₂C₁ ∧ □₂D₁ ≺ □₂D₂)
    □₁C₁ ↔ □₂C₁
    □₁C₂ ↔ □₂C₂
    □₁D₁ ↔ □₂D₁
    □₁D₂ ↔ □₂D₂
    □₁⊥ ↔ □₂⊥

Two of `lesswrong`, with two orders:

    C₁ ↔ □₁□₂C₂ ≼ □₁(□₂D₂ ≺ □₂D₁)
    D₁ ↔ □₁(□₂D₂ ≺ □₂D₁) ≺ □₁□₂C₂
    C₂ ↔ □₂□₁C₁ ≼ □₂(□₁D₁ ≺ □₁D₂)
    D₂ ↔ □₂(□₁D₁ ≺ □₁D₂) ≺ □₂□₁C₁
    □₁C₁ ↔ □₂C₁
    □₁C₂ ↔ □₂C₂
    □₁D₁ ↔ □₂D₁
    □₁D₂ ↔ □₂D₂
    □₁⊥ ↔ □₂⊥

## The claims

Each claim is that something follows from a game, under an assumption:
nothing, or that the system is consistent, `¬□⊥`. With two systems, each
is consistent if the other is, since they prove the same of `⊥`. The
claims are that the bots don’t both defect, `¬(D₁ ∧ D₂)`, that one
doesn’t cooperate while the other defects, `¬(C₁ ∧ D₂)`, and that both
cooperate, `C₁ ∧ C₂`. The games are the same with the bots exchanged, so
`¬(C₁ ∧ D₂)` stands for `¬(D₁ ∧ C₂)` too.

A claim is a theorem if its tableau closes. A claim that is given a
frame here is instead seen not to be a theorem by a model of its
negation, searched for on that frame, which is a smaller model than its
tableau gives: two inconsistent worlds, or worlds of two systems, one
deep or two.

``` python
PAIR, SYSTEMS = "{ sees := [{}, {}] }", "{ sees := [{ system := 1 }, { system := 2 }] }"
DEEP = SYSTEMS.replace(" }", f", sees := {SYSTEMS[10:-2]} }}", 2)

# The bot, its boxes, what is assumed, the claim, and the frame of a countermodel if it has one.
CLAIMS = [
    (noting, ONE, "", "¬(D₁ ∧ D₂)", None),
    (noting, ONE, "consistent", "¬(C₁ ∧ D₂)", None),
    (noting, ONE, "consistent", "C₁ ∧ C₂", PAIR),
    (lesswrong, ONE, "consistent", "¬(D₁ ∧ D₂)", None),
    (lesswrong, ONE, "consistent", "¬(C₁ ∧ D₂)", None),
    (lesswrong, ONE, "consistent", "C₁ ∧ C₂", None),
    (noting, TWO, "consistent", "¬(D₁ ∧ D₂)", SYSTEMS),
    (noting, TWO, "consistent", "¬(C₁ ∧ D₂)", None),
    (lesswrong, TWO, "consistent", "¬(D₁ ∧ D₂)", DEEP),
    (lesswrong, TWO, "consistent", "¬(C₁ ∧ D₂)", None),
]
```

``` python
import os

from rtableau import Decider

rows, models = [], []
with Decider(os.environ["DECIDE_PROVABILITY"], timeout=None) as d:
    for bot, boxes, assumed, claim, frame in CLAIMS:
        given = {"": "⊤", "consistent": f"¬{boxes[0]}⊥"}[assumed]
        argument = d.argument(game(bot, *boxes), f"{given} → {claim}")
        if frame:   # a model of the negation, on a frame
            model = d.model_on(f"¬({argument})", frame)
            found, by = ("not a theorem", "a countermodel") if model else ("undecided", "no model on the frame")
            models += [(bot, boxes, assumed, claim, model)] if model else []
        else:
            found, by = ("a theorem", "its tableau closes") if d.closed(argument) else ("not a theorem", "its tableau is open")
        rows.append((bot.__name__, "one" if boxes == ONE else "two", assumed or "nothing", claim, found, by))
```

## How they came out

| Bot | Orders of proofs | Assumed | Claim | Is | By |
|----|----|----|----|----|----|
| `noting` | one | nothing | `¬(D₁ ∧ D₂)` | **a theorem** | its tableau closes |
| `noting` | one | consistent | `¬(C₁ ∧ D₂)` | **a theorem** | its tableau closes |
| `noting` | one | consistent | `C₁ ∧ C₂` | **not a theorem** | a countermodel |
| `lesswrong` | one | consistent | `¬(D₁ ∧ D₂)` | **a theorem** | its tableau closes |
| `lesswrong` | one | consistent | `¬(C₁ ∧ D₂)` | **a theorem** | its tableau closes |
| `lesswrong` | one | consistent | `C₁ ∧ C₂` | **a theorem** | its tableau closes |
| `noting` | two | consistent | `¬(D₁ ∧ D₂)` | **not a theorem** | a countermodel |
| `noting` | two | consistent | `¬(C₁ ∧ D₂)` | **a theorem** | its tableau closes |
| `lesswrong` | two | consistent | `¬(D₁ ∧ D₂)` | **not a theorem** | a countermodel |
| `lesswrong` | two | consistent | `¬(C₁ ∧ D₂)` | **a theorem** | its tableau closes |

With one order of proofs, two of the post’s bot never both defect, but
need not cooperate, even if the system is consistent; two of the
LessWrong bot cooperate, if it is. With two orders, both bots can defect
on each other, though the systems are consistent. But with one order or
two, and either bot, it is refuted that one cooperates while the other
defects, if the systems are consistent: the bots do the same, whatever
they do.

## Why two of `noting` need not cooperate

What follows is with one order of proofs. `G` is what is hoped for, that
the bots cooperate if the system is consistent. `follows` is the
wrapper’s: whether a sentence follows from sentences that are true and
provable.

``` python
d = Decider(os.environ["DECIDE_PROVABILITY"], timeout=None)
G = "¬□⊥ → C₁ ∧ C₂"
NOTING, LESSWRONG = game(noting, *ONE), game(lesswrong, *ONE)
FIRST = {"F₁": "(□D₁ ≺ □D₂)", "F₂": "(□D₂ ≺ □D₁)"}   # a proof of D₁ is found first, and one of D₂ is


def spelled(sentence):
    """`sentence` with what `F₁` and `F₂` stand for in their place."""
    for letter, comparison in FIRST.items():
        sentence = sentence.replace(letter, comparison)
    return sentence


def table(head, rows):
    print("| " + " | ".join(head) + " |\n|" + "---|" * len(head))
    for row in rows:
        print("| " + " | ".join(row) + " |")
    print()


def says(found):
    return "**follows**" if found else "**doesn't follow**"
```

Write `F₁` for `□D₁ ≺ □D₂`, that a proof of `D₁` is found before any of
`D₂`, and `F₂` for the same with the bots exchanged. The post’s argument
needs three things of them, and then no more is asked of the order of
proofs: the fourth line is of `F₁` and `F₂` as sentence letters.

``` python
post = ["¬(F₁ ∧ F₂)", "D₁ → F₂", "D₂ → F₁"]
argued = [
    (NOTING, spelled(post[0]), "they can't both be first"),
    (NOTING, spelled(post[1]), "bot 1 defects only if a proof of `D₂` came first"),
    (NOTING, spelled(post[2]), "and bot 2 only if one of `D₁` did"),
    (post, "¬(D₁ ∧ D₂)", "so they don't both defect"),
    (post, "¬(D₁ ∧ C₂)", "that one doesn't defect while the other cooperates"),
]
```

| From |  |  |  |
|----|----|----|----|
| the bots | `¬((□D₁ ≺ □D₂) ∧ (□D₂ ≺ □D₁))` | **follows** | they can’t both be first |
| the bots | `D₁ → (□D₂ ≺ □D₁)` | **follows** | bot 1 defects only if a proof of `D₂` came first |
| the bots | `D₂ → (□D₁ ≺ □D₂)` | **follows** | and bot 2 only if one of `D₁` did |
| `¬(F₁ ∧ F₂)`, `D₁ → F₂`, `D₂ → F₁` | `¬(D₁ ∧ D₂)` | **follows** | so they don’t both defect |
| `¬(F₁ ∧ F₂)`, `D₁ → F₂`, `D₂ → F₁` | `¬(D₁ ∧ C₂)` | **doesn’t follow** | that one doesn’t defect while the other cooperates |

That they can’t both be first rules out that both defect. It says
nothing against one being first. More does follow from the bots, and in
a consistent system neither defects:

``` python
more = [
    ("D₁ → □⊥", "a bot defects only in an inconsistent system"),
    ("¬□⊥ ∧ □C₂ → C₁", "in a consistent one, it cooperates if `C₂` is proved"),
    ("¬□⊥ → (C₁ ∧ C₂ ↔ □C₁ ∧ □C₂)", "so there they cooperate just if the proofs they look for are found"),
    ("□⊥ → ¬(D₁ ∧ D₂)", "in an inconsistent system they don't both defect"),
    ("□⊥ → ¬(D₁ ∧ C₂)", "that there one doesn't defect while the other cooperates"),
    (G, "that both cooperate if the system is consistent"),
]
```

| From the bots |  |  |
|----|----|----|
| `D₁ → □⊥` | **follows** | a bot defects only in an inconsistent system |
| `¬□⊥ ∧ □C₂ → C₁` | **follows** | in a consistent one, it cooperates if `C₂` is proved |
| `¬□⊥ → (C₁ ∧ C₂ ↔ □C₁ ∧ □C₂)` | **follows** | so there they cooperate just if the proofs they look for are found |
| `□⊥ → ¬(D₁ ∧ D₂)` | **follows** | in an inconsistent system they don’t both defect |
| `□⊥ → ¬(D₁ ∧ C₂)` | **doesn’t follow** | that there one doesn’t defect while the other cooperates |
| `¬□⊥ → C₁ ∧ C₂` | **doesn’t follow** | that both cooperate if the system is consistent |

### The countermodel

The decider gives the models of the open branches of a tableau one at a
time, and this is the first for `G`:

``` python
argument = d.argument(NOTING, G)
stuck = next(d.models_lean(argument))
```

``` lean
{ sees := [
  { letters := ["C₁", "D₂"], order := [["□D₁", "□C₂"], ["□C₁", "□D₂"]] },
  { letters := ["D₁", "C₂"], order := [["□D₂", "□C₁"], ["□C₂", "□D₁"]] } ] }
```

What holds at its first world, by `satisfied`:

``` python
holds = [
    ("¬□⊥", "the system is consistent"),
    ("¬C₁ ∧ ¬D₁ ∧ ¬C₂ ∧ ¬D₂", "neither bot does anything"),
    ("◇(□⊥ ∧ D₁ ∧ C₂ ∧ F₂)", "it sees a dead end where a proof of `D₂` is first: bot 1 defects, and bot 2 cooperates"),
    ("◇(□⊥ ∧ C₁ ∧ D₂ ∧ F₁)", "and one where a proof of `D₁` is first, and it is the other way round"),
    ("¬□C₁ ∧ ¬□C₂", "so neither proof that the bots look for is found"),
]
for sentence, gloss in holds:
    assert d.satisfied(spelled(sentence), stuck)
```

|  |  |
|----|----|
| `¬□⊥` | the system is consistent |
| `¬C₁ ∧ ¬D₁ ∧ ¬C₂ ∧ ¬D₂` | neither bot does anything |
| `◇(□⊥ ∧ D₁ ∧ C₂ ∧ F₂)` | it sees a dead end where a proof of `D₂` is first: bot 1 defects, and bot 2 cooperates |
| `◇(□⊥ ∧ C₁ ∧ D₂ ∧ F₁)` | and one where a proof of `D₁` is first, and it is the other way round |
| `¬□C₁ ∧ ¬□C₂` | so neither proof that the bots look for is found |

A dead end is a world that sees nothing: the system is inconsistent
there and everything is proved, so what a bot does is settled by the
order of the proofs alone. In a dead end one proof of defection can be
first, though not both, and then one bot defects and the other
cooperates. The first world sees one of each kind, so `C₁` fails in one
and `C₂` in the other, and neither is proved. Each bot searches for
ever.

So the bots need not cooperate because of what they would do if the
system were inconsistent, which the system can’t rule out.

### What is missing

That is all that is missing. Suppose it added that no bot defects in a
dead end. That is consistent with the bots, and with it they cooperate,
by lemmas that `proved` checks: each follows from what it is given, and
the last is `G`.

``` python
missing = "□⊥ → ¬D₁ ∧ ¬D₂"
c1, c2 = "□⊥ ∧ ¬D₁ → C₁", "□⊥ ∧ ¬D₂ → C₂"
dead_end, found = "□⊥ → C₁ ∧ C₂", f"□({G}) → □C₁ ∧ □C₂"
alive = ["¬□⊥ ∧ □C₂ → C₁", "¬□⊥ ∧ □C₁ → C₂"]
loeb = f"□({G}) → ({G})"
MENDED = [
    (NOTING, c1, "In a dead end, a bot that doesn't defect cooperates: the proof it looks for is there."),
    (NOTING, c2, ""),
    ([missing, c1, c2], dead_end, "So in a dead end both cooperate."),
    ([dead_end], found, "If `G` is provable, both cooperate in every world below, dead end or not: the proofs are found."),
    (NOTING, alive[0], "In a consistent system a bot cooperates if the proof it looks for is found."),
    (NOTING, alive[1], ""),
    ([found, *alive], loeb, "So `G` follows from its own provability."),
    ([loeb], G, "And so it is true, by Löb's theorem."),
]
assert d.proved(NOTING + [missing], G, [(given, shown) for given, shown, gloss in MENDED])
assert not d.follows(NOTING + [missing], "□⊥")   # it is consistent
```

| From |  |  |
|----|----|----|
| the bots | `□⊥ ∧ ¬D₁ → C₁` | In a dead end, a bot that doesn’t defect cooperates: the proof it looks for is there. |
| the bots | `□⊥ ∧ ¬D₂ → C₂` |  |
| `□⊥ → ¬D₁ ∧ ¬D₂`, `□⊥ ∧ ¬D₁ → C₁`, `□⊥ ∧ ¬D₂ → C₂` | `□⊥ → C₁ ∧ C₂` | So in a dead end both cooperate. |
| `□⊥ → C₁ ∧ C₂` | `□(¬□⊥ → C₁ ∧ C₂) → □C₁ ∧ □C₂` | If `G` is provable, both cooperate in every world below, dead end or not: the proofs are found. |
| the bots | `¬□⊥ ∧ □C₂ → C₁` | In a consistent system a bot cooperates if the proof it looks for is found. |
| the bots | `¬□⊥ ∧ □C₁ → C₂` |  |
| `□(¬□⊥ → C₁ ∧ C₂) → □C₁ ∧ □C₂`, `¬□⊥ ∧ □C₂ → C₁`, `¬□⊥ ∧ □C₁ → C₂` | `□(¬□⊥ → C₁ ∧ C₂) → (¬□⊥ → C₁ ∧ C₂)` | So `G` follows from its own provability. |
| `□(¬□⊥ → C₁ ∧ C₂) → (¬□⊥ → C₁ ∧ C₂)` | `¬□⊥ → C₁ ∧ C₂` | And so it is true, by Löb’s theorem. |

Without what was added, the fourth line is where it stops. That `G` is
provable says only that the bots cooperate in every world that is not a
dead end, and this bot looks for a proof of `C₂`, which has to hold in
the dead ends too.

## Why two of `lesswrong` cooperate

The LessWrong bot looks for a proof of `□C₂`, not of `C₂`, and defects
on a proof of `F₂`, not on `F₂`. A proof of `□C₂` is about the worlds
two steps down. Each of those is below a world that is not a dead end,
where `G` has both bots cooperate, and what a bot has done it has
provably done, so it has done it further down as well. No dead end is
asked what happens in it.

Here are the same questions asked of both bots.

``` python
def compare(looks):   # `looks` is the box that goes before what the post's bot acts on
    return [
        (f"D₁ → {looks}F₂", "what a bot defects on"),
        (f"¬{looks}⊥ → ¬(D₁ ∧ D₂)" if looks else "¬(D₁ ∧ D₂)", "so they don't both defect: at all, or in a consistent system"),
        ("□⊥ → ¬(D₁ ∧ D₂)", "in a dead end they don't both defect"),
        ("□⊥ → ¬(D₁ ∧ C₂)", "in a dead end one doesn't defect while the other cooperates"),
        (f"¬□⊥ ∧ □{looks}C₂ → C₁", "in a consistent system, a bot cooperates if what it looks for is proved"),
        (f"□({G}) → □{looks}C₁ ∧ □{looks}C₂", "if `G` is provable, what the bots look for is proved"),
        (G, "they cooperate if the system is consistent"),
    ]
```

|  | `noting` |  | `lesswrong` |  |
|----|----|----|----|----|
| what a bot defects on | `D₁ → F₂` | **follows** | `D₁ → □F₂` | **follows** |
| so they don’t both defect: at all, or in a consistent system | `¬(D₁ ∧ D₂)` | **follows** | `¬□⊥ → ¬(D₁ ∧ D₂)` | **follows** |
| in a dead end they don’t both defect | `□⊥ → ¬(D₁ ∧ D₂)` | **follows** | `□⊥ → ¬(D₁ ∧ D₂)` | **doesn’t follow** |
| in a dead end one doesn’t defect while the other cooperates | `□⊥ → ¬(D₁ ∧ C₂)` | **doesn’t follow** | `□⊥ → ¬(D₁ ∧ C₂)` | **doesn’t follow** |
| in a consistent system, a bot cooperates if what it looks for is proved | `¬□⊥ ∧ □C₂ → C₁` | **follows** | `¬□⊥ ∧ □□C₂ → C₁` | **follows** |
| if `G` is provable, what the bots look for is proved | `□(¬□⊥ → C₁ ∧ C₂) → □C₁ ∧ □C₂` | **doesn’t follow** | `□(¬□⊥ → C₁ ∧ C₂) → □□C₁ ∧ □□C₂` | **follows** |
| they cooperate if the system is consistent | `¬□⊥ → C₁ ∧ C₂` | **doesn’t follow** | `¬□⊥ → C₁ ∧ C₂` | **follows** |

In a dead end the LessWrong bot does worse than the post’s: there both
can defect. It doesn’t have to do well there.

### What the order of proofs gives

That `G` follows for the LessWrong bot is in the table at the top, by a
tableau too large to read. Here it is in two parts. The first is what is
used of the order of proofs: nine facts about a bot, each a theorem of
R⁻ from what the bot is. They are written for bot 1, and hold for bot 2
with the bots exchanged.

``` python
def facts(me, you):
    return {
        "stays C": (f"C{me} → □C{me}", "What a bot has done it has provably done: its search is over."),
        "stays D": (f"D{me} → □D{me}", ""),
        "stays F": (f"F{me} → □F{me}", "A proof that was found first provably was."),
        "once": (f"¬(C{me} ∧ D{me})", "A bot doesn't do both."),
        "acts": (f"□□C{you} → C{me} ∨ D{me}", "Once `□C₂` is proved, bot 1 does one thing or the other."),
        "why": (f"D{me} → □F{you}", "It defects only on a proof that a proof of `D₂` is first."),
        "early": (f"□□C{you} ∧ ¬□F{you} → C{me}",
                  "If `□C₂` is proved and that is not, it cooperates: what is proved comes before what is not."),
        "found": (f"F{me} → □D{me}", "A proof that is first is a proof."),
        "late": (f"□D{me} ∧ ◇F{you} → F{you}", "If `D₁` is proved already, `D₂` can't come to be proved before it."),
    }


first = "¬(F₁ ∧ F₂)"
ONE_BOT, OTHER = facts("₁", "₂"), facts("₂", "₁")
for of_bot in ONE_BOT, OTHER:
    for fact, gloss in of_bot.values():
        assert d.follows(LESSWRONG, spelled(fact))
assert d.follows([], spelled(first))
```

|  |  |  |
|----|----|----|
| first | `¬(F₁ ∧ F₂)` | They can’t both be first. |
| stays C | `C₁ → □C₁` | What a bot has done it has provably done: its search is over. |
| stays D | `D₁ → □D₁` |  |
| stays F | `F₁ → □F₁` | A proof that was found first provably was. |
| once | `¬(C₁ ∧ D₁)` | A bot doesn’t do both. |
| acts | `□□C₂ → C₁ ∨ D₁` | Once `□C₂` is proved, bot 1 does one thing or the other. |
| why | `D₁ → □F₂` | It defects only on a proof that a proof of `D₂` is first. |
| early | `□□C₂ ∧ ¬□F₂ → C₁` | If `□C₂` is proved and that is not, it cooperates: what is proved comes before what is not. |
| found | `F₁ → □D₁` | A proof that is first is a proof. |
| late | `□D₁ ∧ ◇F₂ → F₂` | If `D₁` is proved already, `D₂` can’t come to be proved before it. |

### From those, in GL

The second part is of `F₁` and `F₂` as sentence letters. Nothing in it
is a comparison, so the decider knows nothing of the order of proofs but
the facts it is given, and decides in GL. Each lemma is given the facts
and lemmas that it names, and no others.

``` python
def lemmas(me, you):
    mine, theirs = facts(me, you), facts(you, me)
    fact = lambda of, *names: [of[name][0] for name in names]
    deep, dead, safe, coop = f"F{you} → □□⊥", f"F{you} → □⊥", f"D{me} → □⊥", f"¬□⊥ ∧ □□C{you} → C{me}"
    return [
        ([first, *fact(theirs, "found", "why", "stays F")], deep,
         "If a proof of `D₂` is first, bot 2 provably defects, so provably has a proof that one of `D₁` is "
         "first. Two steps down both are first: there is nothing there."),
        ([first, deep, *fact(theirs, "found", "stays F", "early", "stays C", "once")], dead,
         "And nothing one step down. If there were, `F₁` fails there, so it is not proved, and `□□C₁` is, "
         "since `□□⊥` is. So bot 2 cooperates, provably, though it provably defects."),
        ([dead, *fact(mine, "stays D", "why", "late")], safe,
         "So a bot defects only in an inconsistent system. `D₁` is then proved, and `F₂`. In a consistent "
         "system `F₂` holds somewhere below, so it holds already, and the system is inconsistent."),
        ([safe, *fact(mine, "acts")], coop,
         "In a consistent system a bot cooperates if what it looks for is proved."),
    ]


down, loeb = f"□({G}) → □□C₁ ∧ □□C₂", f"□({G}) → ({G})"
ONE_SIDE, OTHER_SIDE = lemmas("₁", "₂"), lemmas("₂", "₁")
BOTH = [
    ([ONE_BOT["stays C"][0], OTHER["stays C"][0]], down,
     "If `G` is provable, what they look for is proved: a world two steps down is below a dead end, with "
     "nothing below it, or below a world where both have cooperated, and so have further down."),
    ([ONE_SIDE[-1][1], OTHER_SIDE[-1][1], down], loeb, "So `G` follows from its own provability."),
    ([loeb], G, "And so it is true, by Löb's theorem."),
]
FACTS = [first] + [fact for of_bot in (ONE_BOT, OTHER) for fact, gloss in of_bot.values()]
assert d.proved(FACTS, G, [(given, shown) for given, shown, gloss in ONE_SIDE + OTHER_SIDE + BOTH])
```

|  | Lemma | From |  |
|----|----|----|----|
| 1 | `F₂ → □□⊥` | first; found, of bot 2; why, of bot 2; stays F, of bot 2 | If a proof of `D₂` is first, bot 2 provably defects, so provably has a proof that one of `D₁` is first. Two steps down both are first: there is nothing there. |
| 2 | `F₂ → □⊥` | first; lemma 1; found, of bot 2; stays F, of bot 2; early, of bot 2; stays C, of bot 2; once, of bot 2 | And nothing one step down. If there were, `F₁` fails there, so it is not proved, and `□□C₁` is, since `□□⊥` is. So bot 2 cooperates, provably, though it provably defects. |
| 3 | `D₁ → □⊥` | lemma 2; stays D; why; late | So a bot defects only in an inconsistent system. `D₁` is then proved, and `F₂`. In a consistent system `F₂` holds somewhere below, so it holds already, and the system is inconsistent. |
| 4 | `¬□⊥ ∧ □□C₂ → C₁` | lemma 3; acts | In a consistent system a bot cooperates if what it looks for is proved. |
| 5 | `□(¬□⊥ → C₁ ∧ C₂) → □□C₁ ∧ □□C₂` | stays C; stays C, of bot 2 | If `G` is provable, what they look for is proved: a world two steps down is below a dead end, with nothing below it, or below a world where both have cooperated, and so have further down. |
| 6 | `□(¬□⊥ → C₁ ∧ C₂) → (¬□⊥ → C₁ ∧ C₂)` | lemma 4; lemma 4, of bot 2; lemma 5 | So `G` follows from its own provability. |
| 7 | `¬□⊥ → C₁ ∧ C₂` | lemma 6 | And so it is true, by Löb’s theorem. |

The first four are of bot 1, and hold of bot 2 with the bots exchanged.
That the bots can’t both be first is used twice, in the first two, and
one box further in than the post’s bot uses it: not of what the bots do,
but of what they have proofs of.

### What there is without each fact

A lemma doesn’t follow without a fact or a lemma that it is given, and
the decider has a countermodel: something that what was left out is
there to exclude. Here is the first for each. There is one exception.
Lemma 2 follows without lemma 1, which is only a stepping stone to it:
its tableau then closes by Löb’s rule, and is harder to read.

``` python
without = []
for n, (given, shown, gloss) in enumerate(ONE_SIDE + BOTH, 1):
    for fact in given:
        model = next(d.models_lean(d.argument([g for g in given if g != fact], shown)), None)
        without.append((n, fact, model))
assert [(n, fact) for n, fact, model in without if model is None] == [(2, ONE_SIDE[0][1])]
```

| Lemma | Without | There can be |
|----|----|----|
| 1 | first: `¬(F₁ ∧ F₂)` | `{ letters := ["F₂"], sees := [ { letters := ["D₂", "F₂"], sees := [ { letters := ["D₂", "F₂", "F₁"] } ] } ] }` |
| 1 | found, of bot 2: `F₂ → □D₂` | `{ letters := ["F₂"], sees := [ { letters := ["F₂"], sees := [ { letters := ["F₂"] } ] } ] }` |
| 1 | why, of bot 2: `D₂ → □F₁` | `{ letters := ["F₂"], sees := [ { letters := ["D₂", "F₂"], sees := [ { letters := ["D₂", "F₂"] } ] } ] }` |
| 1 | stays F, of bot 2: `F₂ → □F₂` | `{ letters := ["F₂"], sees := [ { letters := ["D₂"], sees := [ { letters := ["D₂", "F₁"] } ] } ] }` |
| 2 | first: `¬(F₁ ∧ F₂)` | `{ letters := ["F₂"], sees := [ { letters := ["D₂", "F₂", "F₁"] } ] }` |
| 2 | found, of bot 2: `F₂ → □D₂` | `{ letters := ["F₂", "C₂"], sees := [ { letters := ["F₂", "C₂"] } ] }` |
| 2 | stays F, of bot 2: `F₂ → □F₂` | `{ letters := ["F₂"], sees := [ { letters := ["D₂", "F₁"] } ] }` |
| 2 | early, of bot 2: `□□C₁ ∧ ¬□F₁ → C₂` | `{ letters := ["F₂"], sees := [ { letters := ["D₂", "F₂"] } ] }` |
| 2 | stays C, of bot 2: `C₂ → □C₂` | `{ letters := ["F₂", "C₂"], sees := [ { letters := ["D₂", "F₂"] } ] }` |
| 2 | once, of bot 2: `¬(C₂ ∧ D₂)` | `{ letters := ["F₂", "C₂"], sees := [ { letters := ["D₂", "F₂", "C₂"] } ] }` |
| 3 | lemma 2: `F₂ → □⊥` | `{ letters := ["D₁", "F₂"], sees := [ { letters := ["D₁", "F₂"] } ] }` |
| 3 | stays D: `D₁ → □D₁` | `{ letters := ["D₁"], sees := [ { letters := ["F₂"] } ] }` |
| 3 | why: `D₁ → □F₂` | `{ letters := ["D₁"], sees := [ { letters := ["D₁"] } ] }` |
| 3 | late: `□D₁ ∧ ◇F₂ → F₂` | `{ letters := ["D₁"], sees := [ { letters := ["D₁", "F₂"] } ] }` |
| 4 | lemma 3: `D₁ → □⊥` | `{ letters := ["D₁"], sees := [ { letters := ["C₁"] } ] }` |
| 4 | acts: `□□C₂ → C₁ ∨ D₁` | `{ sees := [ {} ] }` |
| 5 | stays C: `C₁ → □C₁` | `{ sees := [ { letters := ["C₁", "C₂"], sees := [ { letters := ["C₂"] } ] } ] }` |
| 5 | stays C, of bot 2: `C₂ → □C₂` | `{ sees := [ { letters := ["C₁", "C₂"], sees := [ { letters := ["C₁"] } ] } ] }` |
| 6 | lemma 4: `¬□⊥ ∧ □□C₂ → C₁` | `{ letters := ["C₂"], sees := [ {} ] }` |
| 6 | lemma 4, of bot 2: `¬□⊥ ∧ □□C₁ → C₂` | `{ letters := ["C₁"], sees := [ {} ] }` |
| 6 | lemma 5: `□(¬□⊥ → C₁ ∧ C₂) → □□C₁ ∧ □□C₂` | `{ sees := [ { letters := ["C₁", "C₂"], sees := [ {} ] } ] }` |
| 7 | lemma 6: `□(¬□⊥ → C₁ ∧ C₂) → (¬□⊥ → C₁ ∧ C₂)` | `{ sees := [ {} ] }` |

Without “they can’t both be first” there is a world where both are, one
step down or two, and that is all that stands between a proof of `D₂`
being first and a consistent system. Each model is a Lean term, as
[below](#the-countermodels).

## The countermodels

Each is a Lean term, a world and the worlds below it, as the wrapper’s
`satisfied` takes one: the `letters` that hold at the world, the worlds
it `sees`, the `system` it is of, and the `order` in which boxed
formulas are first witnessed there.

Two of `noting`, with one order, consistent, where `C₁ ∧ C₂` fails:

``` lean
{ sees := [
  { letters := ["D₂", "C₁"], order := [["□C₂"], ["□D₁"], ["□D₂"], ["□C₁"]] },
  { letters := ["D₁", "C₂"], order := [["□D₂"], ["□C₂"], ["□C₁"], ["□D₁"]] } ] }
```

Two of `noting`, with two orders, consistent, where `¬(D₁ ∧ D₂)` fails:

``` lean
{ letters := ["D₁", "D₂"], order := [["□₁D₂"], ["□₁D₁"], ["□₂D₁"], ["□₂D₂"]], sees := [
  { system := 1, letters := ["D₁", "D₂"] },
  { system := 2, letters := ["D₁", "D₂"] } ] }
```

Two of `lesswrong`, with two orders, consistent, where `¬(D₁ ∧ D₂)`
fails:

``` lean
{ letters := ["D₂", "D₁"], order := [["□₂D₂"], ["□₂D₁"], ["□₁D₁"], ["□₁D₂"]], sees := [
  { system := 1, letters := ["D₂", "D₁"], sees := [
    { system := 1, letters := ["D₂", "D₁"] },
    { system := 2, letters := ["D₂", "D₁"] } ] },
  { system := 2, letters := ["D₂", "D₁"], sees := [
    { system := 1, letters := ["D₂", "D₁"] },
    { system := 2, letters := ["D₂", "D₁"] } ] } ] }
```

## Rendering

`README.md` is rendered from `README.qmd` by
[Quarto](https://quarto.org), which runs the Python above. A GitHub
action does it whenever `README.qmd` is changed on `main`, and commits
the result. To do it by hand, with Lean on the path and the decider
checked out:

    $ DECIDE_PROVABILITY=/path/to/decide-provability uv run quarto render README.qmd
