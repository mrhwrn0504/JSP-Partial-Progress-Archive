#!/usr/bin/env python3
"""Exact checks for the IAS intersecting spread-family obstruction.
Only Python standard library. No assertions of the sunflower conjecture.
"""
from fractions import Fraction
from math import comb, ceil
from itertools import combinations, product


def family(m, k):
    """Rows B_i={(i,j):j in range(k)}. Each member has one full row."""
    blocks = [set((i,j) for j in range(k)) for i in range(m)]
    for i in range(m):
        other = [j for j in range(m) if j != i]
        for choices in product(range(k), repeat=m-1):
            yield frozenset(blocks[i] | {(j,c) for j,c in zip(other,choices)})


def prob_by_type(m, k, counts):
    counts = list(counts)
    large = [v for v in counts if v >= 2]
    t = sum(counts)
    if len(large) >= 2:
        return Fraction(0)
    if len(large) == 1:
        q = large[0]
        return Fraction(1, m * k**(t-q))
    return Fraction(m+(k-1)*t, m * k**t)


def exact_parameter_bounds(m, k):
    # R_* = min(km/(m+k-1), m**(1/k))
    a = Fraction(k*m,m+k-1)
    b = m**(1/k)
    return a, b, min(float(a), b)


def check(m, k):
    fs = list(family(m, k))
    assert len(fs) == m*k**(m-1)
    assert len(set(fs)) == len(fs)
    assert {len(s) for s in fs} == {m+k-1}
    assert all(fs[i] & fs[j] for i in range(len(fs)) for j in range(i+1,len(fs)))
    # Every nonzero containment event is one of two canonical types.
    R = exact_parameter_bounds(m,k)[2]
    checked = 0
    for counts in product(range(k+1),repeat=m):
        if sum(counts)==0: continue
        p=prob_by_type(m,k,counts)
        if p:
            assert float(p)*(R**sum(counts)) <= 1+1e-9,(m,k,counts,p,R)
        checked+=1
    # Explicit three-petal sunflower, when m>=3, k>=2.
    if m>=3 and k>=2:
        core=frozenset((j,0) for j in range(m))
        petals=[core | frozenset((i,j) for j in range(1,k)) for i in range(3)]
        assert len(set(petals)) == 3
        assert all(s in fs for s in petals)
        assert all(petals[i]&petals[j] == core for i,j in combinations(range(3),2))
    print(f'm={m}, k={k}, |F|={len(fs)}, uniform_size={m+k-1}, R*={R:.9f}, types_checked={checked}: PASS')

if __name__=='__main__':
    for m,k in [(3,2),(4,2),(4,3),(5,3),(6,3)]:
        check(m,k)
    print('All finite exact-type and pairwise-intersection checks passed.')

# A separate finite check for the sharp intersecting linear construction.
def check_linear(n):
    # Points of the universe are graph edges {i,j} of K_(n+1).
    verts=range(n+1)
    fs=[frozenset(frozenset((i,j)) for j in verts if j!=i) for i in verts]
    assert len(fs)==n+1
    assert all(len(s)==n for s in fs)
    assert all(len(a&b)==1 for a,b in combinations(fs,2))
    assert all(not (a&b == a&c == b&c) for a,b,c in combinations(fs,3))
    print(f'linear intersecting n={n}, size={len(fs)}, sunflowerfree: PASS')

if __name__=='__main__':
    for n in range(2,8):
        check_linear(n)
