"""Graph traversal and topological ordering.

BFS/DFS are O(V + E) in the reachable subgraph; the topological sort is
O(V + E) and rejects cycles. Adjacency is represented as a mapping from
vertices to iterables of neighbors. Traversal order follows input order."""
from __future__ import annotations
from collections import deque


def bfs(graph, start):
    """Traverse reachable vertices breadth-first in O(V+E)."""
    if start not in graph:
        return []
    q = deque([start])
    seen = {start}
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph.get(u, []):
            if v not in seen:
                seen.add(v)
                q.append(v)
    return order


def dfs(graph, start):
    """Depth-first preorder, iteratively to avoid Python recursion limits."""
    if start not in graph:
        return []
    order, seen, stack = ([], set(), [start])
    while stack:
        u = stack.pop()
        if u in seen:
            continue
        seen.add(u)
        order.append(u)
        # Reverse neighbors because the explicit traversal stack is LIFO.
        stack.extend(reversed(graph.get(u, [])))
    return order


def topological_sort(graph):
    """Return a topological order; raise ValueError on cycles."""
    indegree = {u: 0 for u in graph}
    for u, neighbors in graph.items():
        for v in neighbors:
            indegree.setdefault(v, 0)
            indegree[v] += 1
    q = deque([u for u, d in indegree.items() if d == 0])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph.get(u, []):
            indegree[v] -= 1
            if indegree[v] == 0:
                q.append(v)
    if len(order) != len(indegree):
        raise ValueError('graph contains a cycle')
    return order
