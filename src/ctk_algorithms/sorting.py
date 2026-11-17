"""Comparison-based sorting implementations.

Quadratic sorts are useful for small inputs; merge sort offers O(n log n)
time with O(n) auxiliary storage; quicksort here returns a new list and
can degrade to quadratic time with unfavorable partitioning.
Values must be mutually comparable. The functions do not mutate input."""
from __future__ import annotations


def bubble_sort(a):
    """Return a sorted copy using adjacent swaps; O(n²) worst-case."""
    a = list(a)
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = (a[i + 1], a[i])
                swapped = True
        if not swapped:
            break
    return a


def selection_sort(a):
    """Return a sorted copy by selecting each suffix minimum; O(n²)."""
    a = list(a)
    for i in range(len(a)):
        smallest = i
        for j in range(i + 1, len(a)):
            if a[j] < a[smallest]:
                smallest = j
        a[i], a[smallest] = (a[smallest], a[i])
    return a


def insertion_sort(a):
    """Return a sorted copy by insertion; O(n²) worst-case."""
    a = list(a)
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a


def merge_sort(a):
    """Return a stable sorted copy in O(n log n) time."""
    if len(a) <= 1:
        return list(a)
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out


def quicksort(a):
    """Return a sorted copy of totally ordered elements; reject NaN/unordered pairs.

    Returns a sorted copy; the input sequence is not modified.
    """
    items = list(a)
    # Even a singleton must reject NaN, which bypasses comparisons.
    if any((x != x for x in items)):
        raise ValueError('quicksort requires ordered elements; NaN is not allowed')

    def sort(values):
        """Recursively partition values and concatenate the ordered groups."""
        if len(values) <= 1:
            return values
        pivot = values[len(values) // 2]
        lower, equal, higher = ([], [], [])
        for x in values:
            try:
                if x < pivot:
                    lower.append(x)
                elif x == pivot:
                    equal.append(x)
                elif x > pivot:
                    higher.append(x)
                else:
                    raise ValueError('quicksort requires a total order (no unordered elements)')
            except TypeError as exc:
                raise TypeError('quicksort elements must be mutually comparable') from exc
        return sort(lower) + equal + sort(higher)
    return sort(items)
