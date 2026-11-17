"""Executable connections between discrete-math ideas and code."""
from itertools import combinations, permutations
from math import gcd


def implication(p: bool, q: bool) -> bool:
    """Evaluate material implication: false only when p is true and q is false."""
    return (not p) or q


def truth_table_implication():
    """Enumerate all Boolean input pairs and their implication result."""
    return [(p, q, implication(p, q)) for p in (False, True) for q in (False, True)]


def power_set(items):
    """Return the subsets of a collection with distinct hashable items."""
    items = list(items)
    return [set(c) for r in range(len(items) + 1) for c in combinations(items, r)]


def relation_is_reflexive(universe, relation):
    """Check that every element is related to itself."""
    return all((x, x) in relation for x in universe)


def induction_sum_formula(n: int) -> bool:
    """Computational check of 1+...+n = n(n+1)/2 over the supplied input."""
    return sum(range(1, n + 1)) == n * (n + 1) // 2


def mod_inverse_bruteforce(a, m):
    """Find a positive modular inverse by search, or return None if absent."""
    if gcd(a, m) != 1:
        return None
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return None


def pigeonhole_demo(objects: int, boxes: int) -> bool:
    """Returns whether pigeonhole principle guarantees a collision."""
    return objects > boxes

if __name__=='__main__':
    print(truth_table_implication())
    print(power_set({1,2,3}))
    print(induction_sum_formula(100))
    print(mod_inverse_bruteforce(3,11))
