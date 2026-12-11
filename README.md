# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dimasaripamungkas23-max/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dimasaripamungkas23-max/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest exact minimum spanning tree solver for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) "Minimum Spanning Tree Blitz: Fastest Solver Wins" ($2, no entry fee). One program, `main.py`, Python 3.13 standard library only.

## Run it

```sh
python3.13 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## How it works

Kruskal's algorithm: sort all edges by weight once, then take an edge
whenever its ends sit in different components (iterative union-find with
path halving and union by size), stopping as soon as `n - 1` edges are
taken. Loops are dropped while the edge list is built. Input is parsed
with a single C-level `split` + `map(int, ...)`, and the union-find
`find` is inlined in the main loop, so the constant factors stay low —
the bounty is scored on CPU time.

## Correctness

- All 7 public examples pass byte-for-byte (including the practice test:
  17,600 vertices / 50,600 edges in ~0.15 s wall, cap 1.5 s).
- 540 randomized graphs (small, random trees, repeated weights 1–3,
  disconnected components, long chains up to 5,000 vertices) verified
  against an independent Prim's-algorithm reference: 0 failures.
- Hidden-scale shapes timed locally: dense 390 vertices / 77,865 edges
  ~0.16 s, chain 49,800 vertices ~0.15 s, star 39,600 vertices ~0.13 s,
  disconnected 49,800 vertices ~0.15 s — all far inside the 1.05–1.28 s
  per-test caps.

Edge cases handled: `n = 1` (answer `0`), `m = 0` with `n > 1` (`-1`),
loops, repeated edges, weight `0`, weights up to `2^62 - 1`, answers
past `2^63` (exact Python integers throughout), and isolated vertices
(`-1`).

## Entry

- Bounty: [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
- Entries close 2026-12-16T01:00:00Z, result due 2027-01-07T05:00:00Z.
- License: MIT.
