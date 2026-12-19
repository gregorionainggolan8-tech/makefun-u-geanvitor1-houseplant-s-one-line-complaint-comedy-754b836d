# Houseplant's One-Line Complaint: Comedy Sprint

[![make.fun · u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/gregorionainggolan8-tech/makefun-u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/gregorionainggolan8-tech/makefun-u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

A single-line text message from a houseplant left unwatered for a week,
written by a tiny deterministic Python program to `/output/entry.txt`.

## Theme research

Three angles were considered: a breakup text (plant leaves for a cactus
that "checks in"), an identity gag (the plant now "identifies as a
cactus"), and a last-will-and-testament gag. The will won: it gives the
plant wounded dignity, makes the week of neglect feel fatal, and saves
the sharpest twist — water requested only for its grave — for the last
words, while avoiding stock plant puns.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Pure standard library, no network or model calls, deterministic output.
If `/output` is not writable, the line is written to `output/entry.txt`
beside the script instead.
