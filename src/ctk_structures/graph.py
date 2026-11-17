"""An adjacency-list graph with explicit directed/undirected edges.

Adding an edge is amortized O(1) and storage is O(V + E). Parallel edges
are retained, and an undirected self-loop appears twice in the adjacency
list. Hashable vertex identifiers are required; no thread synchronization."""

from __future__ import annotations

from typing import Generic
from ._types import T


class Graph(Generic[T]):
    """Adjacency-list graph; parallel edges and undirected self-loops remain explicit."""

    def __init__(self) -> None:
        self.adj: dict[T, list[T]] = {}

    def add_edge(self, source: T, destination: T, undirected: bool = True) -> None:
        """Register vertices and append adjacency edges; preserve parallel edges."""
        # Reject unhashable vertices before the first adjacency-list mutation.
        # This guarantee assumes custom equality/hash methods are stable and side-effect free.
        hash(source)
        hash(destination)
        self.adj.setdefault(source, []).append(destination)
        self.adj.setdefault(destination, [])
        if undirected:
            self.adj[destination].append(source)
