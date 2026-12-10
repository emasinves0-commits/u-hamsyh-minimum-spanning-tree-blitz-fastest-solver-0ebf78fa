# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/emasinves0-commits/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/emasinves0-commits/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver in Python 3.13 (standard library only).
Reads one graph from `/input/<id>.in` and writes the exact MST total weight
(or `-1` when the graph is not connected) to `/output/<id>.out`.

Approach: bulk integer parsing, one C-speed sort of the edges, then Kruskal
with an inline union-find (path halving + union by size) and early exit the
moment the tree is complete. Weights and the running total stay exact Python
integers throughout, so totals past 2^63 print in full.
