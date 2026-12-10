"""Exact checks for three-petal sunflower-free families and link pair counts.
Run with Python 3.10 or newer. Uses only the standard library.
"""
from collections import Counter
from itertools import combinations
from math import comb


def weights(s):
    values = [1]
    for i in range(1, s + 1):
        values.append(1 + sum(comb(i, j) * values[j] for j in range(i)))
    return values


def upper_bound(k, s):
    return 1 + sum(w * comb(k, j) for j, w in enumerate(weights(s)))


def formal_profile(k):
    size = upper_bound(k, k - 1)
    counts = [0] * k
    assert size % 2 == 0
    for j in reversed(range(k)):
        larger = sum(comb(i, j) * counts[i] for i in range(j + 1, k))
        counts[j] = size * comb(k, j) // 2 + larger
    assert sum(counts) == comb(size, 2)
    return size, counts


def verify_family(family, k):
    counts = Counter((a & b).bit_count() for a, b in combinations(family, 2))
    size = len(family)
    for j in range(k):
        larger = sum(comb(i, j) * counts[i] for i in range(j + 1, k))
        assert 2 * counts[j] <= size * comb(k, j) + 2 * larger
    assert size <= upper_bound(k, max(counts, default=0))


def exhaustive(k):
    edges = [sum(1 << v for v in edge) for edge in combinations(range(5), k)]
    forbidden = []
    for i, j, h in combinations(range(len(edges)), 3):
        a, b, c = edges[i], edges[j], edges[h]
        if (a & b) == (a & c) == (b & c):
            forbidden.append((1 << i) | (1 << j) | (1 << h))
    checked = 0
    for mask in range(1, 1 << len(edges)):
        if any(mask & triple == triple for triple in forbidden):
            continue
        verify_family([a for i, a in enumerate(edges) if mask & (1 << i)], k)
        checked += 1
    return checked


if __name__ == "__main__":
    for rank in (2, 3, 4, 6, 10, 12):
        size, profile = formal_profile(rank)
        print(f"k={rank}, formal size={size}, counts={profile}")
    for rank, expected in [(2, 252), (3, 387)]:
        count = exhaustive(rank)
        assert count == expected
        print(f"k={rank}, {count} nonempty sunflower-free families on 5 points: PASS")

