# FairBots that search proofs in different orders

`check.py` has [decide-provability](https://github.com/transhumanist-atom-understander/decide-provability)
decide six claims about the bots of [the post](tumblr-posts/one-proof-system.md):

    $ uv run check.py /path/to/decide-provability

With one order of proofs, two of the post's bot never both defect, but need not cooperate; two
of the LessWrong bot cooperate. With two orders, both bots can defect on each other, even if sound.

Needs the multimodal branches, pull requests decide-provability#3 and wrap-provability#5.
