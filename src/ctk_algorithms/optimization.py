"""Greedy interval selection and dynamic-programming coin change.

Interval selection sorts by finishing time, O(n log n). Coin change is
O(amount * number_of_coins) time and O(amount) space; nonpositive coin
values are ignored, and unsatisfiable amounts return -1."""
from __future__ import annotations
from math import inf


def activity_selection(intervals):
    """Greedy maximum-size compatible interval subset."""
    result = []
    last_end = -inf
    for start, end in sorted(intervals, key=lambda x: (x[1], x[0])):
        if start >= last_end:
            result.append((start, end))
            last_end = end
    return result


def coin_change_min(coins, amount):
    """Minimum coin count, -1 if impossible; nonpositive coins are ignored.

    Snapshot the denominations so one-shot iterators work at every DP step.
    """
    if amount < 0:
        return -1
    coins = tuple(coins)
    dp = [inf] * (amount + 1)
    dp[0] = 0
    for x in range(1, amount + 1):
        for c in coins:
            if c > 0 and c <= x:
                dp[x] = min(dp[x], dp[x - c] + 1)
    return -1 if dp[amount] == inf else int(dp[amount])
