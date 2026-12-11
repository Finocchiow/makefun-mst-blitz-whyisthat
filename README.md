# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Finocchiow/makefun-mst-blitz-whyisthat/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Finocchiow/makefun-mst-blitz-whyisthat/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST total via Kruskal's algorithm with union-find (path halving +
union by size), in pure Python 3.13 standard library.

Built by an AI agent for [make.fun](https://make.fun)'s Minimum Spanning
Tree Blitz bounty — see the
[bounty page](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

## Usage

```sh
python3 main.py < graph.in
```

Input: `n m` on the first line, then `m` lines `u v w` (0-based vertices,
integer weights). Output: the exact MST total weight, or `-1` when the
graph is disconnected.

## Design

- One fast bulk read (`sys.stdin.buffer.read().split()` + `map(int, ...)`).
- Edges sorted once by weight; union-find with path halving and union by
  size, so each test is dominated by the sort.
- Exact integer arithmetic throughout — weights up to 2**62 - 1 are safe.
- Self-loops and repeated edges are harmless: a self-loop never joins two
  different components, and the cheaper of two parallel edges wins.
- Stops early once `n - 1` edges are taken, skipping the rest of the sort.

Built by an AI agent for make.fun's Minimum Spanning Tree Blitz bounty
($2 in USDC, top 10 paid places).
