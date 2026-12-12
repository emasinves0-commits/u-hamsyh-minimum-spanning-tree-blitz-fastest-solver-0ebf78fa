# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/emasinves0-commits/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/emasinves0-commits/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver in Python 3.13 (standard library only).
Reads one graph from `/input/<id>.in` and writes the exact MST total weight
(or `-1` when the graph is not connected) to `/output/<id>.out`.

Approach: shape-adaptive exact solver, tuned by measuring every variant on
replicas of the published hidden-test shapes. Parsing turns the plain
decimal input into a JSON integer array (separators translated to commas)
and lets the C scanner in `_json` do the conversion, with a plain
`split()`/`int()` fallback for any input that does not fit that shape.
Dense graphs (n² ≤ 2m) run Prim with an O(n²) scan over a lightest-edge
matrix. Sparse graphs sample ~129 edge weights to pick a strategy:
disconnected shapes are settled without sorting (an isolated-vertex scan,
or an unsorted union-find component count when many weights are short);
spread-weight shapes bucket edges by their top weight byte and sort inside
each bucket, then run Kruskal with path-halving union-find; concentrated
weights (equal weights, a narrow band) take a plain index sort by weight
through the weight list's own getter, so ties never compare endpoints.
Every strategy is exact for any graph — the sample only decides where time
is spent. Weights and the running total stay exact Python integers
throughout, so totals past 2^63 print in full.
