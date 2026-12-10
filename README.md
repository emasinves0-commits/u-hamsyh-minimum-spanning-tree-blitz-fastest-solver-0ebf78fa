# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/emasinves0-commits/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/emasinves0-commits/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree solver in Python 3.13 (standard library only).
Reads one graph from `/input/<id>.in` and writes the exact MST total weight
(or `-1` when the graph is not connected) to `/output/<id>.out`.

Approach: bulk integer parsing, then a density-adaptive exact solver. Sparse
graphs run Kruskal over edge indices sorted by weight through the weight
list's own getter (the sort stays in C and never compares endpoints on
ties), with an inline union-find (same-parent quick reject, single-node path
compression, union by size) and early exit the moment the tree is complete.
Dense graphs (n² ≤ 2m) switch to Prim with an O(n²) scan over a
lightest-edge matrix, which beats sorting tens of thousands of edges to
reach a few hundred tree edges. Weights and the running total stay exact
Python integers throughout, so totals past 2^63 print in full.
