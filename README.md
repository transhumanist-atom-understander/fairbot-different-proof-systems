# FairBots that search proofs in different orders

[The post](tumblr-posts/one-proof-system.md) defines a FairBot and notes that two of them can't
defect on each other *as long as they search proofs in the same order*.
[`fairbots.tex`](fairbots.tex) looks at that bot, and at the bot of
[the LessWrong post](https://www.lesswrong.com/posts/4Ehdscv6z9avpkmQy/cooperation-with-simultaneous-proof-search),
with [decide-provability](https://github.com/transhumanist-atom-understander/decide-provability),
through [its Python wrapper](https://github.com/transhumanist-atom-understander/wrap-provability).
Everything in it that is said to follow, or not to, was decided when it was rendered, and every
model in it was found or checked then.

## What it finds

- With one order of proofs, two of the post's bot never both defect, but need not cooperate,
  even if the system is consistent. Two of the LessWrong bot cooperate, if it is.
- With two orders of proofs, both bots can defect on each other, though the systems are
  consistent.
- With one order or two, and either bot, one doesn't cooperate while the other defects, if the
  systems are consistent.
- Why the post's bot need not cooperate: that two proofs can't each be found before the other
  rules out that both bots defect, and not that one defects while the other cooperates. That
  can happen where the system is inconsistent, which the system can't rule out, and the bot
  looks for a proof that has to hold there too. If no bot defected there, they would cooperate.
- Why the LessWrong bot does: it looks for a proof one box further in, which asks nothing of
  those worlds. The proof is given as ten facts about the order of proofs and seven lemmas from
  them in GL, with a countermodel for each lemma without each fact.

## Files

- [`fairbots.qmd`](fairbots.qmd) is the source: prose, and the Python that asks the decider.
- [`fairbots.tex`](fairbots.tex) is rendered from it by [Quarto](https://quarto.org), with
  `fairbots.pdf`, which is not kept here: `pdflatex fairbots.tex` typesets it. Edit the source,
  not the rendering.

## Rendering

A GitHub action renders the document whenever `fairbots.qmd` is changed on `main`, and commits
`fairbots.tex`. To do it by hand, with Lean on the path, the decider checked out, and a LaTeX that
has the packages `forest` and `lmodern`:

    $ DECIDE_PROVABILITY=/path/to/decide-provability uv run quarto render fairbots.qmd
