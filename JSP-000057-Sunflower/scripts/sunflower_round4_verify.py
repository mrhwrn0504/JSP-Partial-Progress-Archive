"""Round 4: exact verification of parameterized intersection-trace theorem.

For an r-sunflower-free family of distinct n-sets, define w(F) as the
maximum number of DIFFERENT intersections A & B of one fixed size t,
where A is fixed and B ranges over F\\{A}.  For any r >= 3,
|F| <= (1+(r-2)*w)**n.  For w=1 this is (r-1)**n, sharp.
The proofs are mathematical; this program checks finite examples.
"""
from itertools import combinations, product
from collections import Counter
import random


def sunflower_exists(family, r=3):
    for sub in combinations(family, r):
        core = sub[0] & sub[1]
        if all(a & b == core for a, b in combinations(sub, 2)):
            return True
    return False


def rank_trace_width(family):
    w = 0
    for a in family:
        rank_traces = {}
        for b in family:
            if a != b:
                x = a & b
                rank_traces.setdefault(len(x), set()).add(x)
        w = max(w, *(map(len, rank_traces.values()))) if rank_traces else max(w, 0)
    return w


def nested_intersections(family):
    for a in family:
        traces = {a & b for b in family if b != a}
        for x, y in combinations(traces, 2):
            if not (x <= y or y <= x):
                return False
    return True


def prefix_tree(q, n):
    return [frozenset(tuple(word[:i]) for i in range(1, n + 1))
            for word in product(range(q), repeat=n)]


def check(family, n, r=3):
    assert all(len(a) == n for a in family)
    assert len(family) == len(set(family))
    if not sunflower_exists(family, r):
        w = rank_trace_width(family)
        assert len(family) <= (1 + (r - 2)*w)**n, (family, w)
        if nested_intersections(family):
            assert len(family) <= (r - 1)**n


# Optimal binary/ternary/etc prefix-tree constructions for nested traces.
for q in (2, 3, 4):
    for n in range(1, {2:5, 3:4, 4:3}[q]):
        F = prefix_tree(q, n)
        assert len(F) == q**n
        assert nested_intersections(F)
        assert not sunflower_exists(F, q+1)
        check(F, n, q+1)
        print(f'prefix q={q}, n={n}: |F|={len(F)}, sunflower-free for r={q+1}')

# The known 10-triple family has a higher local rank-trace width.
seed_str = ['012','015','023','034','045','124','134','135','235','245']
seed = [frozenset(map(int, x)) for x in seed_str]
assert not sunflower_exists(seed, 3)
print('ten-triple seed: |F|=10, rank_trace_width=', rank_trace_width(seed),
      'nested=', nested_intersections(seed))
check(seed, 3)

# Exhaustively check all subfamilies of 2-sets on a six-point universe.
all_edges = [frozenset(x) for x in combinations(range(6), 2)]
max_sf_free = 0
max_sf_and_nested = 0
checked = 0
for bitset in range(1 << len(all_edges)):
    fam = [all_edges[i] for i in range(len(all_edges)) if (bitset >> i) & 1]
    checked += 1
    if sunflower_exists(fam, 3):
        continue
    max_sf_free = max(max_sf_free, len(fam))
    check(fam, 2)
    if nested_intersections(fam):
        max_sf_and_nested = max(max_sf_and_nested, len(fam))
print('exhaustive n=2, universe=6: tested', checked,
      'max 3-sunflower-free=', max_sf_free,
      'max locally nested=', max_sf_and_nested)
assert max_sf_free == 6
assert max_sf_and_nested == 4

# Deterministic random test for 3-sets on a six-point universe.
random.seed(20261120)
all_triples = [frozenset(x) for x in combinations(range(6), 3)]
for _ in range(2000):
    fam = [x for x in all_triples if random.randrange(2)]
    check(fam, 3)
# Family dual to K_{n+1}: linear-intersecting and sunflower-free,
# yet w(F)=n can grow without bound (so fixed-w assumption is essential).
for n in range(2, 9):
    family = [frozenset((min(i,j),max(i,j)) for j in range(n+1) if j!=i)
              for i in range(n+1)]
    assert not sunflower_exists(family,3)
    assert rank_trace_width(family) == n
    check(family,n,3)
    print(f'dual K_{n+1}: n={n}, |F|={len(family)}, w={rank_trace_width(family)}')

print('2000 randomized finite checks on 3-sets: passed')
for r in (4, 5):
    for _ in range(1000):
        fam = [x for x in all_triples if random.randrange(2)]
        check(fam, 3, r)
    print(f'1000 randomized finite checks on 3-sets for r={r}: passed')
print('ALL FINITE CHECKS PASSED')
