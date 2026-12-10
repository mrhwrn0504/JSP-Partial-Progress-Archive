#!/usr/bin/env python3
"""Round 6: finite exact checks of the link-intersection spectrum criterion.
No third-party packages are required; all set and sunflower checks are exact.
"""
from itertools import combinations, product
from collections import defaultdict
from math import comb


def all_links(family):
    family = tuple(map(frozenset, family))
    cores = {frozenset()}
    for A in family:
        for k in range(len(A) + 1):
            cores.update(map(frozenset, combinations(A, k)))
    for K in cores:
        link = tuple(A - K for A in family if K <= A)
        if link:
            assert len({len(X) for X in link}) == 1
            assert len(link) == len(set(link))
            yield K, link


def is_sunflower_free(family, r=3):
    family = tuple(map(frozenset, family))
    for group in combinations(family, r):
        meet = group[0] & group[1]
        if all(x & y == meet for x, y in combinations(group, 2)):
            return False
    return True


def spectrum(link, A):
    d = len(A)
    layers = defaultdict(set)
    for B in link:
        if B == A:
            continue
        T = A & B
        if 1 <= len(T) < d:
            layers[len(T)].add(T)
    return {t:len(Ts) for t,Ts in layers.items()}


def worst_gap(family, B, r=3):
    """Return maximum LHS-RHS in the spectral inequality across all links."""
    s = r - 2
    gap = 0.0
    worst = None
    for K, link in all_links(family):
        d = len(link[0])
        if d <= 1:
            continue
        rhs = (1 - B**(-(d - 1))) / s
        for A in link:
            counts = spectrum(link, A)
            lhs = sum(count * B**(-t) for t,count in counts.items())
            if lhs - rhs > gap:
                gap = lhs - rhs
                worst = (K, A, counts, d, lhs, rhs)
    return gap, worst


def critical_B(family, r=3):
    if worst_gap(family, 1.0, r)[0] <= 1e-12:
        return 1.0
    lo, hi = 1.0, 2.0
    while worst_gap(family, hi, r)[0] > 1e-12:
        hi *= 2
    for _ in range(45):
        mid = (lo + hi)/2
        if worst_gap(family, mid, r)[0] <= 1e-12:
            hi = mid
        else:
            lo = mid
    return hi


def prefix_family(n, q=2):
    return [frozenset((j, tuple(a[:j])) for j in range(1, n + 1))
            for a in product(range(q), repeat=n)]


def example_families():
    triangles = [frozenset((0,1)),frozenset((1,2)),frozenset((0,2)),
                 frozenset((3,4)),frozenset((4,5)),frozenset((3,5))]
    ten_triples = [frozenset(map(int, x)) for x in
                   ('012','015','023','034','045','124','134','135','235','245')]
    return [('two disjoint triangles', triangles),
            ('binary-prefix n=2',prefix_family(2)),
            ('binary-prefix n=3',prefix_family(3)),
            ('ten intersecting triples',ten_triples)]


def main():
    for name, fam in example_families():
        assert is_sunflower_free(fam), f'Found a 3-sunflower in {name}'
        n=len(next(iter(fam)))
        assert all(len(A)==n for A in fam)
        assert len(set(fam)) == len(fam)
        B = critical_B(fam)
        bound = 2*B**(n-1)
        assert len(fam) < bound + 1e-6, (name, len(fam), bound)
        # The weighted decomposition is an exact partition for every anchor.
        for A in fam:
            fibers = defaultdict(int)
            for X in fam:
                if X != A:
                    fibers[frozenset(A & X)] += 1
            assert 1+sum(fibers.values()) == len(fam)
        print(f'{name}: n={n}, |F|={len(fam)}, B_min={B:.9f}, '
              f'weighted_bound={bound:.9f}, PASS')
    # Exact test at the sharp lower dimension.
    six = example_families()[0][1]
    assert worst_gap(six, 3)[0] <= 1e-12
    assert worst_gap(six, 2.999)[0] > 0
    four = prefix_family(2)
    assert worst_gap(four, 2)[0] <= 1e-12
    assert worst_gap(four, 1.999)[0] > 0
    print('Sharp witnesses: triangle union needs B=3; prefix n=2 needs B=2. ALL PASS.')


if __name__ == '__main__':
    main()


def product_triangles(t):
    base = example_families()[0][1]
    return [frozenset((i, v) for i, edge in enumerate(edges) for v in edge)
            for edges in product(base, repeat=t)]


def verify_fiber_mass(family):
    family = tuple(map(frozenset, family))
    for A in family:
        fibers = defaultdict(list)
        for B in family:
            if B != A:
                fibers[A & B].append(B)
        assert sum(map(len, fibers.values())) == len(family)-1
        for T, cls in fibers.items():
            m=len(cls)
            degrees = defaultdict(int)
            for B in cls:
                for x in B-A:
                    degrees[x] += 1
            energy=sum(v*(v-1)//2 for v in degrees.values())
            assert energy >= m*(m-1)//2
    return True


def spectral_root_product(t):
    n=2*t
    def defect(B):
        # N_j=binomial(n,j) for 1 <= j < n.
        return sum(comb(n,j) * B**(-j)
                   for j in range(1,n)) - (1-B**(-(n-1)))
    lo,hi=1.0, max(3.0,4*n)
    for _ in range(60):
        mid=(lo+hi)/2
        if defect(mid)>0: lo=mid
        else: hi=mid
    return hi


def extra_checks():
    print('----- Product obstruction and mass-energy check -----')
    for t in (1,2):
        family=product_triangles(t)
        assert is_sunflower_free(family)
        assert verify_fiber_mass(family)
        A=family[0]
        S=spectrum(family,A)
        assert all(S.get(j,0) == comb(2*t,j)
                   for j in range(1,2*t))
        fibers=defaultdict(int)
        for B in family:
            fibers[A & B] +=1
        assert sum(m*m for m in fibers.values()) ==12**t
        print('t=',t,'n=',2*t,'members=',len(family),'intersection profile=',S,
              'collision sum=',sum(m*m for m in fibers.values()),'PASS')
    for t in (1,2,3,5,10,20):
        root=spectral_root_product(t)
        print(f't={t}, n={2*t}, spectral minimum B (original family)={root:.7f}, B/n={root/(2*t):.6f}')
    print('All extended checks PASS.')

if __name__ == '__main__':
    extra_checks()


def verify_cross_fiber(family):
    family = tuple(map(frozenset, family))
    assert all(x & y for x, y in combinations(family, 2))
    for A in family:
        fibers=defaultdict(list)
        for B in family:
            if B != A:
                fibers[A & B].append(B)
        keys=list(fibers)
        for T, S in combinations(keys,2):
            if T & S:
                continue
            L,R=fibers[T],fibers[S]
            dl=defaultdict(int)
            dr=defaultdict(int)
            for X in L:
                for x in X-A:
                    dl[x]+=1
            for Y in R:
                for y in Y-A:
                    dr[y]+=1
            assert len(L)*len(R) <= sum(dl[x]*dr[x] for x in dl)
    return True

if __name__ == '__main__':
    assert verify_cross_fiber(example_families()[-1][1])
    print('Cross-fiber mass inequality: ten intersecting triples PASS.')
