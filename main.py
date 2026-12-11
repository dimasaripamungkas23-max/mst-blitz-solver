#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz — fastest exact solver.

Reads one undirected weighted graph from /input/<id>.in and writes the
exact total weight of a minimum spanning tree (or -1 when the graph is
not connected) to /output/<id>.out.

Algorithm: Kruskal with iterative union-find (path halving + union by
size). Edges are sorted once by weight; the scan stops as soon as n-1
edges are taken. Loops are dropped while building the edge list.

Speed notes (the bounty is scored on CPU time, caps ~1.05-1.28 s per
hidden test, interpreter start included):
  * input is parsed with a single C-level split + map(int, ...);
  * edges are plain (weight, u, v) tuples so Timsort compares the
    weight first and nothing else is touched per comparison;
  * find/union are inlined in the main loop with locals bound;
  * no output is printed; the answer is written as one line.
Only the Python 3.13 standard library is used. No network.
"""

import os
import sys


def solve() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    names = os.listdir(in_dir)
    in_path = os.path.join(in_dir, names[0])
    case_id = names[0][:-3] if names[0].endswith(".in") else names[0]
    out_path = os.path.join(out_dir, case_id + ".out")

    with open(in_path, "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        # Build the edge list, dropping loops (they never join a tree).
        edges = []
        append = edges.append
        it = iter(nums)
        next(it)
        next(it)
        for u, v, w in zip(it, it, it):
            if u != v:
                append((w, u, v))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        taken = 0
        total = 0
        need = n - 1

        for w, u, v in edges:
            # find(u) with path halving
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            # find(v) with path halving
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                # union by size
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break

        ans = total if taken == need else -1

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as fh:
        fh.write(str(ans) + "\n")


if __name__ == "__main__":
    solve()
