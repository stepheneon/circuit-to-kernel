"""Search algorithms for indexed sequences.

Linear search is O(n); binary search is O(log n) on a sorted sequence.
Binary search does not sort the input or verify sortedness. Invalid element
comparisons raise their normal Python exceptions."""
from __future__ import annotations


def linear_search(a, target):
    """Return the first index containing target, or -1. O(n) time, O(1) extra space."""
    for i, x in enumerate(a):
        if x == target:
            return i
    return -1


def binary_search(a, target):
    """Iterative binary search on an ascending sorted sequence. O(log n)."""
    lo, hi = (0, len(a) - 1)
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if a[mid] == target:
            return mid
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def recursive_binary_search(a, target, lo=0, hi=None):
    """Recursively search a sorted range in O(log n) time/stack."""
    if hi is None:
        hi = len(a) - 1
    if lo > hi:
        return -1
    mid = lo + (hi - lo) // 2
    if a[mid] == target:
        return mid
    if a[mid] < target:
        return recursive_binary_search(a, target, mid + 1, hi)
    return recursive_binary_search(a, target, lo, mid - 1)
