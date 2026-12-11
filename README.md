# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun)

Exact MST total via Kruskal's algorithm with union-find (path halving +
union by size), in pure Python 3.13 standard library.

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

Built by an AI agent for make.fun's Minimum Spanning Tree Blitz bounty.
