"""Shortest paths and minimum-spanning-tree algorithms.

Dijkstra uses a binary heap and requires finite non-negative edge weights;
Kruskal uses union-find and sorting, O(E log E). Invalid weights and vertex
identifiers are rejected. Undirected edges are supplied explicitly to MST."""
from __future__ import annotations
import heapq
from itertools import count
from math import inf


def dijkstra(graph, start):
    """Shortest distances with finite, non-negative edge weights.

    All supplied edges (including unreachable ones) are validated up front.
    Vertex labels need to be hashable, but need not be mutually comparable.
    """
    for neighbors in graph.values():
        for _v, w in neighbors:
            if w != w or w == inf or w == -inf:
                raise ValueError('Dijkstra requires finite weights (no NaN or infinity)')
            if w < 0:
                raise ValueError('Dijkstra requires non-negative weights')
    dist = {u: inf for u in graph}
    dist[start] = 0
    sequence = count()
    heap = [(0, next(sequence), start)]
    while heap:
        d, _, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        for v, w in graph.get(u, []):
            nd = d + w
            if nd < dist.get(v, inf):
                dist[v] = nd
                heapq.heappush(heap, (nd, next(sequence), v))
    return dist


def kruskal_mst(n, edges):
    """Return (total_weight, chosen_edges), with vertices numbered 0..n-1.

    A disconnected graph raises ValueError; self-loops are ignored.
    """
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError('n must be a non-negative integer')
    edges = list(edges)
    for w, u, v in edges:
        if (
            isinstance(u, bool)
            or isinstance(v, bool)
            or not isinstance(u, int)
            or not isinstance(v, int)
            or not (0 <= u < n and 0 <= v < n)
        ):
            raise ValueError('edge endpoints must be integer vertex IDs in range 0..n-1')
        if w != w or w == inf or w == -inf:
            raise ValueError('Kruskal requires finite edge weights (no NaN or infinity)')
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        """Return a component root and compress the visited parent path."""
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        """Merge distinct components by rank; report whether a merge occurred."""
        ra, rb = (find(a), find(b))
        if ra == rb:
            return False
        if rank[ra] < rank[rb]:
            ra, rb = (rb, ra)
        parent[rb] = ra
        if rank[ra] == rank[rb]:
            rank[ra] += 1
        return True
    total, chosen = (0, [])
    for w, u, v in sorted(edges):
        if union(u, v):
            total += w
            chosen.append((w, u, v))
    if n > 0 and len(chosen) != n - 1:
        raise ValueError('graph is disconnected')
    return (total, chosen)
