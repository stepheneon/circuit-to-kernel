"""Knuth–Morris–Pratt substring matching.

Prefix-function construction is O(m); searching is O(n + m), with O(m)
auxiliary memory. Empty patterns match at position zero."""
from __future__ import annotations


def kmp_prefix(pattern):
    """Build the KMP prefix-fallback table in O(m) time."""
    pi = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j and pattern[i] != pattern[j]:
            j = pi[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        pi[i] = j
    return pi


def kmp_search(text, pattern):
    """Find the first substring match in O(n+m) time."""
    if pattern == '':
        return 0
    pi = kmp_prefix(pattern)
    j = 0
    for i, ch in enumerate(text):
        while j and ch != pattern[j]:
            j = pi[j - 1]
        if ch == pattern[j]:
            j += 1
            if j == len(pattern):
                return i - len(pattern) + 1
    return -1
