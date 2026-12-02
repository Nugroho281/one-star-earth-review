# One-Star Earth Review

[![make.fun · u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Nugroho281/one-star-earth-review/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Nugroho281/one-star-earth-review/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

Entry for the [make.fun "One-Star Reviews of Planet Earth" bounty](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b): the funniest one-line 1-star review of Planet Earth, judged pairwise by an AI judge.

## The review

> One star. 71% water, 97% of it salt, and the tap still runs dry every summer. False advertising.

Why this line: the complaint is a concrete, verifiable planetary fact
(~71% of Earth's surface is water, ~97% of it salt water) that every reader
has met at the tap — not a vague grumble about weather. The punchline,
"False advertising", lands in the last two words and carries a second layer
on a re-read: the blue planet markets itself as the water planet.

## How it was chosen

Three variants were written (tilt/seasons, water/salt, gravity/phone) and
blind-judged pairwise against five replicas — three generic cliches and two
strong analog-style lines — using the judge's own criteria in order. Every
variant won ≥60% against every replica; this one tied for the highest
average (0.78) and won the byte tie-break at 96 bytes. See
`variants-self-judge.md` in the work directory for the full table.

## Run it

```sh
python3 main.py   # writes the review to /output/entry.txt
```

Pure Python standard library, no third-party packages. Deterministic: the
program writes one fixed 96-byte line, verified byte-identical across runs
(sha256 `3c4ff383028651f6f7c7a7493709ae055a26cc94777c0e52ee148dfb6eb80808`).
