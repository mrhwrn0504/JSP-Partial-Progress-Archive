"""Erdos--Rado sunflower conjecture, round 1: small exact checks.

These are finite verifications only, NOT a proof of the conjecture.
All exhaustive tests use exact integer/set operations.
"""
from itertools import combinations
from math import comb


def is_sunflower_three(sets):
    a, b, c = map(set, sets)
    return (a & b) == (a & c) == (b & c)


def num_sunflowers(family):
    return sum(is_sunflower_three(triple) for triple in combinations(family, 3))


# The classical 10-member intersecting 3-uniform family.
P10 = [
    (0, 1, 2), (0, 1, 5), (0, 2, 3), (0, 3, 4), (0, 4, 5),
    (1, 2, 4), (1, 3, 4), (1, 3, 5), (2, 3, 5), (2, 4, 5),
]
assert len(P10) == 10
assert len(set(P10)) == 10
assert all(len(set(e)) == 3 for e in P10)
assert all(set(a).intersection(b) for a, b in combinations(P10, 2))
assert all(sum(v in e for e in P10) == 5 for v in range(6))
assert num_sunflowers(P10) == 0
print("P10: 10 members; 45 intersecting pairs; 120 triples; 0 sunflowers")

# The extremal 2-uniform family: two disjoint triangles.
E6 = [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]
assert num_sunflowers(E6) == 0
print("E6: 6 edges; 20 triples; 0 sunflowers")

# Product on disjoint ground sets: 6 * 6 = 36 four-element sets.
E6_product = [
    tuple(sorted((*a, *(b + 6 for b in bb))))
    for a in E6 for bb in E6
]
assert len(E6_product) == 36 == len(set(E6_product))
assert all(len(e) == 4 for e in E6_product)
assert num_sunflowers(E6_product) == 0
print(f"E6 x E6: 36 sets; {comb(36,3)} triples; 0 sunflowers")

# Closed form for the well-known iterated P10 blow-up.
for t in range(1, 5):
    rank = 3**t
    size = 10**((rank - 1)//2)
    print(f"P10 blow-up t={t}: set_size={rank}, family_size={size}")
print("All finite checks passed. The infinite induction is mathematical, not computational.")
