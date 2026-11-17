"""Domain modules for the public algorithms API."""
from .searching import linear_search, binary_search, recursive_binary_search
from .sorting import bubble_sort, selection_sort, insertion_sort, merge_sort, quicksort
from .graph_traversal import bfs, dfs, topological_sort
from .weighted_graphs import dijkstra, kruskal_mst
from .recursion import factorial, max_subarray_divide_conquer
from .optimization import activity_selection, coin_change_min
from .string_matching import kmp_prefix, kmp_search

__all__ = [
    'linear_search',
    'binary_search',
    'recursive_binary_search',
    'bubble_sort',
    'selection_sort',
    'insertion_sort',
    'merge_sort',
    'quicksort',
    'bfs',
    'dfs',
    'topological_sort',
    'dijkstra',
    'kruskal_mst',
    'factorial',
    'max_subarray_divide_conquer',
    'activity_selection',
    'coin_change_min',
    'kmp_prefix',
    'kmp_search',
]
