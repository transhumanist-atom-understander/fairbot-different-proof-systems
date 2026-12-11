# FairBots that search proofs in different orders

`check_fairbots.py` generates sentences about the FairBots of
[the post](tumblr-posts/one-proof-system.md) and has
[decide-provability](https://github.com/transhumanist-atom-understander/decide-provability)
say which are theorems, through
[its wrapper](https://github.com/transhumanist-atom-understander/wrap-provability). Boxes of
several systems are experimental, so both are on their branch `claude/zealous-dijkstra-s7jz75`:
`pyproject.toml` asks for the wrapper there, and the decider is a checkout given to the script.

    $ git clone -b claude/zealous-dijkstra-s7jz75 https://github.com/transhumanist-atom-understander/decide-provability
    $ uv run check_fairbots.py decide-provability --models > results.txt

That takes a quarter of an hour, most of it on the few tableaux that are too large.
[`results.txt`](results.txt) is what it printed, with the countermodels. The docstring of the
script says what the bots, the settings and the claims are.

## What it found

With one order of proofs, the post is right about its bot, read literally: `¬(D₁ ∧ D₂)` is a
theorem. But that bot does not provably cooperate with itself, even if the system is sound:
there is a model where neither bot finds anything. The LessWrong bot does, if the system is
consistent, by the chain of lemmas of the wrapper's README.

With two orders of the proofs of one system, neither bot works. Both can defect on each other,
with the system sound, in a model whose first world has the proofs in the order

    □₁D₂ ≺ □₁D₁ ≺ □₂D₁ ≺ □₂D₂

for the post's bot, which is each bot finding the proof that the other defects before the proof
that it does itself: the post's "which defection proof came first?" has an answer for each
order. The LessWrong bot has the opponent's boxes inside its own, `C₁ ↔ □₁□₂C₂ ≼ □₁(□₂D₂ ≺ □₂D₁)`,
so each asks about the other's order, and for it the model has `□₂D₂ ≺ □₂D₁` and
`□₁D₁ ≺ □₁D₂`: in each order the proof that its own bot defects comes first, which is what the
other bot is looking for. So mutual
cooperation is not a theorem either, for either bot. Two systems with nothing assumed of them
are the same. What survives in every setting: no bot both cooperates and defects, no bot is
exploited if its system is consistent, and if the systems are sound one cooperates if and only
if the other does.

"Two orders of one system" is `□₁X ↔ □₂X` as a premise, for the sentences the bots search for,
the letters and `⊥`: the logic is told no more than that of the two being one system. The
countermodels found have each world below the first twice, once for each system, with the
same letters, so the two systems do prove the same there.

Three claims are undecided, of two bots with two boxes: that one cooperates if and only if the
other does, if the systems are only consistent. The tableau is too large, and no countermodel
was found on a small frame.
