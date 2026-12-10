#!/usr/bin/env python3
"""Round 5: finite checks for hereditary intersection-spectrum sufficient condition.

No finite computation is presented as a proof of the infinite theorem.
"""
from collections import Counter
from itertools import combinations, product


def sunflower_r(family,r):
    for chosen in combinations(family,r):
        intersections = [a & b for a,b in combinations(chosen,2)]
        if all(x==intersections[0] for x in intersections):
            return chosen
    return None


def sunflower3(family):
    return sunflower_r(family,3)


def profile(family):
    """Maximum number of distinct intersection sets, grouped by size."""
    m = Counter()
    for a in family:
        types={}
        for b in family:
            if b != a:
                x=a&b
                types.setdefault(len(x),set()).add(x)
        for t,sets in types.items():
            m[t]=max(m[t], len(sets))
    return dict(sorted(m.items()))


def hereditary_profile(family):
    """Check all cores relevant to >=2-member links (others are vacuous)."""
    candidate={frozenset()}
    for a,b in combinations(family,2):
        inter=tuple(a&b)
        for k in range(len(inter)+1):
            candidate.update(map(frozenset,combinations(inter,k)))
    result=Counter()
    worst={}
    for k in candidate:
        link=[a-k for a in family if k<=a]
        if len(link)<2: continue
        p=profile(link)
        for t,num in p.items():
            if num>result[t]:
                result[t]=num; worst[t]=k
    return dict(sorted(result.items())),worst,len(candidate)


def needed_C(hprof):
    c=1
    while any(c**t < count for t,count in hprof.items() if t>0):
        c+=1
    return c


def pair_block(N,L):
    blocks={}
    for i in range(N):
        for j in range(i+1,N):
            blocks[i,j]=frozenset((i,j,z) for z in range(L))
    return [frozenset().union(*(v for (i,j),v in blocks.items() if i==a or j==a)) for a in range(N)]


def prefix_tree(q,n):
    return [frozenset(x[:j] for j in range(1,n+1)) for x in product(range(q),repeat=n)]


def main():
    # Prior ten-triple seed, non-sunflower and pairwise intersecting.
    strings='012 015 023 034 045 124 134 135 235 245'.split()
    seed=[frozenset(int(c) for c in word) for word in strings]
    assert sunflower3(seed) is None
    assert all(a&b for a,b in combinations(seed,2))
    h,_,ncores=hereditary_profile(seed)
    print('TEN-TRIPLE SEED: n=3, sets=10, root profile=',profile(seed))
    print('  hereditary profile=',h,'minimum integer C=',needed_C(h),'cores=',ncores)
    assert needed_C(h)>1  # Otherwise 10<=2**3 would follow from the theorem.

    # Prefix family: width 1 in every nontrivial link.
    for q in (2,3):
        fam=prefix_tree(q,3)
        assert sunflower_r(fam,q+1) is None
        h,_,ncores=hereditary_profile(fam)
        print(f'PREFIX q={q} n=3: sets={len(fam)} hereditary profile={h} cores={ncores}')
        assert all(v<=1 for v in h.values())

    # Family with unbounded raw width, but constant hereditary exponential spectrum.
    fam=pair_block(N=9,L=3)
    assert len({len(s) for s in fam}) == 1
    assert sunflower3(fam) is None
    root=profile(fam)
    h,worst,ncores=hereditary_profile(fam)
    print('PAIR BLOCK N=9, L=3: set_size=',len(fam[0]),'sets=',len(fam))
    print('  raw root profile=',root,'hereditary profile=',h,'minimum integer C=',needed_C(h),'cores=',ncores)
    assert root.get(3)==8
    assert needed_C(h)==2
    # Product extension: exponential-size (as prefix depth grows), with raw width >= 4.
    base=pair_block(N=5,L=2)
    paths=prefix_tree(q=2,n=3)
    product_family=[a|frozenset(('prefix',x) for x in p) for a in base for p in paths]
    assert sunflower3(product_family) is None
    h,_,_=hereditary_profile(product_family)
    assert needed_C(h)==2
    print('TENSOR N=5, L=2, depth=3: sets=',len(product_family),
          'set_size=',len(product_family[0]), 'hereditary C=',needed_C(h),
          'root intersection width=',max(profile(product_family).values()))

    # Independent check of the two scalar induction recurrences.
    for r in (3,4,5,6):
        s=r-2
        for C in (1,2,3,4):
            alpha=(s+1)*C
            h=[0]+[s]
            for n in range(2,9):
                h.append(s+s*sum(C**t*h[n-t] for t in range(1,n)))
            for n in range(1,9):
                f=1+sum(C**t*h[n-t] for t in range(n))
                assert h[n]<=s*alpha**(n-1),(r,C,n,'H')
                assert f<=alpha**n,(r,C,n,'F')
    print('Induction majorants checked for r=3..6, C=1..4, n=1..8.')
    print('All assertions passed. These are finite checks, not a proof of the general theorem.')

if __name__=='__main__':
    main()
