"""Minimum spanning tree total via Kruskal with union-find.

Reads n m then m edges (u v w) from stdin, prints the exact MST total
weight, or -1 when the graph is disconnected. Weights are exact Python
integers (up to 2**62 - 1), so no float rounding is involved.
"""

import sys


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, m = data[0], data[1]
    parent = list(range(n))
    size = [1] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    nums = data[2:]
    edges = []
    append = edges.append
    for i in range(0, m * 3, 3):
        append((nums[i + 2], nums[i], nums[i + 1]))
    edges.sort()
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        ru = find(u)
        rv = find(v)
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    sys.stdout.write(str(total if taken == need else -1))


if __name__ == "__main__":
    solve()
