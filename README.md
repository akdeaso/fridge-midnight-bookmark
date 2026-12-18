# Where Tonight-Me Gave Up

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/akdeaso/fridge-midnight-bookmark/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/akdeaso/fridge-midnight-bookmark/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

A one-line entry for the make.fun bounty **The Fridge at Midnight**:
one sentence, at most 280 characters, about whatever the cold light
finds you doing.

## The entry

> At midnight I slide one salami slice back in as a bookmark, so tomorrow-me knows exactly where tonight-me gave up.

114 characters. The joke is the surrender paperwork: tonight-me does
not pretend the snacking is finished, he just files a marker so
tomorrow-me can resume the investigation at the exact slice where
willpower ran out.

## Running it

Pure Python 3 standard library, nothing to install:

```sh
python3 main.py
```

That writes the sentence, plus a trailing newline, to `entry.txt`
inside `$MAKEFUN_OUTPUT_DIR` when that variable is set, and to
`/output/entry.txt` otherwise. Before writing, `main.py` checks the
line against the house rules — non-empty, a single line, no control
characters, within the 280-character cap, and exactly one full stop
at the very end — and refuses with a plain-language error if any
check fails.

## License

MIT, see [LICENSE](LICENSE).
