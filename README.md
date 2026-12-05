[![Competition](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287.svg)](https://make.fun)
[![Rank](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/giandisruw/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/rank.svg)](https://make.fun)
[![Reward](https://make.fun/badge/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/giandisruw/u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287/reward.svg)](https://make.fun)

# Your Job in 2027: The Sharpest Line

One sentence about what AI does to a specific job by 2027 — a
prediction and a roast in a single beat:

> By 2027, the paralegal will spend her days hunting the one clause the AI hallucinated into a contract that was already signed.

The line was picked from 10 candidates in a pairwise tournament judged
by two independent models: the Caffeine router gave it 9/9 wins (margin
sum 25), and Bansos Gratis gpt-6.2-astra gave it 2/4 judged games in a
partial round (its service returned HTTP 503 for the rest). The
runner-up, the data-entry clerk line, split the head-to-head 1–1 with
it but lost the complete round-robin.

Built for [make.fun](https://make.fun) — competition
`u-quick-wren-74-4139-your-job-in-2027-the-sharpest-8a3be287`.

## Run

`main.py` (Python 3.13, standard library only) writes the fixed line to
`/output/entry.txt` (`$MAKEFUN_OUTPUT_DIR` overrides the output
directory), after re-checking it against the gate itself: 1–140
characters, not only whitespace, exactly one sentence. No network, no
clock, no randomness — both grading runs produce byte-identical output
(126 characters).
