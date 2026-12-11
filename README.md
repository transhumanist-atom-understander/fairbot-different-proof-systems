# FairBots that search proofs in different orders


<!-- README.md is rendered from README.qmd: edit that, not this. -->

[The post](tumblr-posts/one-proof-system.md) defines a FairBot and notes
that two of them can’t defect on each other *as long as they search
proofs in the same order*. Here
[decide-provability](https://github.com/transhumanist-atom-understander/decide-provability),
through [its Python
wrapper](https://github.com/transhumanist-atom-understander/wrap-provability),
decides six claims about that bot and about the bot of [the LessWrong
post](https://www.lesswrong.com/posts/4Ehdscv6z9avpkmQy/cooperation-with-simultaneous-proof-search),
with one order of proofs and with two.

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
nothing, or that the system is consistent, `¬□⊥`, or that each system is
sound about the bots, `□X → X`. A claim is a theorem if its tableau
closes. Where the tableau is too large to build, the claim is seen not
to be a theorem by a model of its negation, searched for on a frame
given here: two inconsistent worlds, or worlds of two systems, one deep
or two.

``` python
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
```

``` python
import os

from rtableau import Decider

rows, models = [], []
with Decider(os.environ["DECIDE_PROVABILITY"], timeout=None) as d:
    for bot, boxes, assumed, claim, frame in CLAIMS:
        given = {"": "⊤", "consistent": f"¬{boxes[0]}⊥",
                 "sound": " ∧ ".join(f"({box}{x} → {x})" for box in dict.fromkeys(boxes) for x in ABOUT)}[assumed]
        argument = d.argument(game(bot, *boxes), f"{given} → {claim}")
        if frame:   # the tableau is too large: a model of the negation, on a frame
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
| `noting` | one | sound | `C₁ ∧ C₂` | **not a theorem** | a countermodel |
| `lesswrong` | one | consistent | `¬(D₁ ∧ D₂)` | **a theorem** | its tableau closes |
| `lesswrong` | one | consistent | `C₁ ∧ C₂` | **a theorem** | its tableau closes |
| `noting` | two | sound | `¬(D₁ ∧ D₂)` | **not a theorem** | a countermodel |
| `lesswrong` | two | sound | `¬(D₁ ∧ D₂)` | **not a theorem** | a countermodel |

With one order of proofs, two of the post’s bot never both defect, but
need not cooperate, even if the system is sound; two of the LessWrong
bot cooperate, if it is consistent. With two orders, both bots can
defect on each other, even if both systems are sound.

## The countermodels

Each is a Lean term, a world and the worlds below it, as the wrapper’s
`satisfied` takes one: the `letters` that hold at the world, the worlds
it `sees`, the `system` it is of, and the `order` in which boxed
formulas are first witnessed there.

Two of `noting`, with one order, sound, where `C₁ ∧ C₂` fails:

``` lean
{ sees := [
  { letters := ["D₂", "C₁"], order := [["□C₂"], ["□D₁"], ["□D₂"], ["□C₁"]] },
  { letters := ["D₁", "C₂"], order := [["□D₂"], ["□C₂"], ["□C₁"], ["□D₁"]] } ] }
```

Two of `noting`, with two orders, sound, where `¬(D₁ ∧ D₂)` fails:

``` lean
{ letters := ["D₁", "D₂"], order := [["□₁D₂"], ["□₁D₁"], ["□₂D₁"], ["□₂D₂"]], sees := [
  { system := 1, letters := ["D₁", "D₂"] },
  { system := 2, letters := ["D₁", "D₂"] } ] }
```

Two of `lesswrong`, with two orders, sound, where `¬(D₁ ∧ D₂)` fails:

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
