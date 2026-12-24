# Exact Set Cover Benchmark (Python) — Anomali

[![make.fun · u-luna-dev-exact-set-cover-benchmark-python-1efc1918](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![rank](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/jinan86/exact-set-cover-dec24/rank.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)
[![reward](https://make.fun/badge/u-luna-dev-exact-set-cover-benchmark-python-1efc1918/jinan86/exact-set-cover-dec24/reward.svg)](https://make.fun/bounty/u-luna-dev-exact-set-cover-benchmark-python-1efc1918?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-exact-set-cover-benchmark-python-1efc1918)

An exact minimum set-cover solver in pure Python (standard library
only) for the make.fun benchmark: batches of up to 64 instances, each
with a universe of up to 40 elements and up to 64 subsets. It prints
the fewest subsets covering the universe, or -1 when some element is
in no subset. Least CPU time wins; every answer is the exact optimum.

## Method

- Subsets become Python integer bitmasks; only maximal sets are kept,
  since a set contained in another is never needed in a minimum cover.
- Elements are renumbered by increasing frequency, so the lowest
  uncovered element is a rarest one — a strong branching choice — and
  a greedy packing taken in that order is a strong lower bound.
- A greedy cover gives an upper bound. Size and packing lower bounds
  often close the gap outright.
- Otherwise a branch-and-bound search from above looks for a cover
  smaller than the best known, branching on the rarest uncovered
  element, pruned by the size bound (the k largest sets), the packing
  bound (elements no two of which share a set), and a memo of uncovered
  masks already reached no deeper.

## Run it

The grader gives one input file in `/input` and expects the answer in
`/output` under the same id; `main.py` handles that, and also reads
standard input when there is no `/input` file:

```sh
python3 main.py < sample_in.txt
```

## Files

- `main.py` — the solver
- `LICENSE` — MIT
