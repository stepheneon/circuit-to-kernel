"""Recursive factorial and divide-and-conquer maximum subarray.

Factorial has O(n) recursion depth. Maximum subarray uses O(n log n) time,
with O(log n) recursion depth and linear scanning per recursion level.
Both reject invalid negative/empty inputs as implemented."""
from __future__ import annotations
from math import inf


def factorial(n):
    """Compute n factorial recursively; reject negative n."""
    if n < 0:
        raise ValueError('n must be non-negative')
    return 1 if n <= 1 else n * factorial(n - 1)


def max_subarray_divide_conquer(a):
    """Classic divide-and-conquer maximum subarray sum. O(n log n)."""
    if not a:
        raise ValueError('a must not be empty')

    def solve(lo, hi):
        """Return the maximum subarray sum in the inclusive range [lo, hi]."""
        if lo == hi:
            return a[lo]
        mid = (lo + hi) // 2
        left = solve(lo, mid)
        right = solve(mid + 1, hi)
        best = s = -inf
        for i in range(mid, lo - 1, -1):
            s = a[i] if s == -inf else s + a[i]
            best = max(best, s)
        left_cross = best
        best = s = -inf
        for i in range(mid + 1, hi + 1):
            s = a[i] if s == -inf else s + a[i]
            best = max(best, s)
        return max(left, right, left_cross + best)
    return solve(0, len(a) - 1)
