[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/yudi04cod/aica-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/yudi04cod/aica-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — Fastest Solver

Referral code: 38m33ybw

A speed-first exact MST solver in pure Python 3 (standard library only, no
network). It reads the single graph file in `/input/<id>.in` and writes the
answer to `/output/<id>.out`; stdin/stdout are not used.

## Method

Kruskal's algorithm, tuned for CPython:

- The header line is parsed first, so `n == 1` (answer `0`) and `m < n - 1`
  (answer `-1`) return without tokenising the body.
- The body is parsed with `map(int, data.split())` consumed three tokens at
  a time via `zip(it, it, it)` — measured faster than indexing a materialised
  list of ints or calling `int()` per token in a comprehension.
- Each edge is packed into a single int, `(w << 32) | (u << 16) | v`
  (valid because `u, v < 50000 < 2**16`), so sorting plain ints sorts by
  weight. Loops (`u == v`) are dropped during packing.
- Union-find is iterative with path halving and union by size, inlined in
  the scan loop, with early exit once `n - 1` edges are accepted.
- The total is a Python int throughout, so answers beyond 2^63 are exact.

Prim's algorithm with a binary heap was benchmarked against this on dense,
sparse, chain, star, repeated-weight and disconnected shapes and lost on
every one, so Kruskal is used unconditionally.

## Input / output

Input: first line `n m`, then `m` lines `u v w` (0-based, undirected,
`0 <= w < 2^62`; loops and multi-edges allowed; `1 <= n <= 50000`,
`0 <= m <= 100000`).

Output: one line with the exact total weight of a minimum spanning tree,
or `-1` if the graph is disconnected. A single vertex answers `0`.

## Files

- `main.py` — the solver (entrypoint).
- `README.md` — this file.
- `LICENSE` — MIT.
