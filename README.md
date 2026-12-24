# Set Cover Blitz — exact minimum set cover, fast

[![make.fun · u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![rank](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/pamahorl99/makefun-setcover-20261224-evening/rank.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)
[![reward](https://make.fun/badge/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499/pamahorl99/makefun-setcover-20261224-evening/reward.svg)](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499)

Entry for the make.fun bounty
[Set Cover Blitz: Minimum Subsets in Least CPU](https://make.fun/bounty/u-bryanphan-set-cover-blitz-minimum-subsets-in-least-bce0e499).

`main.py` (Python 3, standard library only) reads a batch of exact set-cover
instances (`T` instances, each `U M` followed by `M` subset lines of the form
`k e1 ... ek`, with `U <= 40` and `M <= 64`) from the single `.in` file in
`$MAKEFUN_INPUT_DIR` (falling back to `/input`) and writes one answer per
instance to the matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (falling back
to `/output`): the fewest subsets whose union is the whole universe
`{0..U-1}`, or `-1` when some element is in no subset. With no input file
present it reads standard input and writes standard output, which makes
local sample checks easy.

## Method

Per instance, subsets are bitmasks over at most 40 elements.

1. Drop empty, duplicate and dominated subsets (a subset of another subset
   can never help). If the union is not the universe, answer `-1`.
2. Renumber elements by increasing degree, so the lowest uncovered bit is
   always a most-constrained element to branch on. Order subsets by size,
   breaking ties toward subsets covering rare elements.
3. Lower bounds: `ceil(U / largest subset)` and greedy packings (elements
   no two of which share a subset), taken in both degree orders.
   Upper bound: the greedy cover.
4. Iterative deepening from the lower bound: a depth-first decision search
   "can the uncovered mask be covered with `r` subsets?" branching on the
   subsets that cover the lowest uncovered element, pruned by the size and
   packing bounds (the packing check exits as soon as it exceeds `r`) and
   memoised on failed uncovered masks. Near the root, branches are ordered
   by immediate gain; deeper down the static subset order is cheaper. The
   first `r` that succeeds is the exact minimum, and if the lower bound
   already meets the greedy cover, no search runs at all.

## Run

```sh
python3 -P -s main.py < sample.txt
```

Licensed under the MIT License; see `LICENSE`.
