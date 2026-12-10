#!/usr/bin/env python3
"""Finite, exact checks for the Sunflower Conjecture round-2 notes.

This checks small examples only; it does NOT prove the conjecture.
Uses the Python standard library; run: python sunflower_round2_verify.py
"""
from itertools import combinations, product
from math import comb
from collections import Counter


def sunflower_triple(sets):
    a, b, c = sets
    return (a & b) == (a & c) == (b & c)


def max_graph_sunflower_free(v_count):
    """Exhaustively enumerate edge families on v_count vertices (v_count<=6)."""
    edges = list(combinations(range(v_count), 2))
    E = [frozenset(e) for e in edges]
    forbidden = []
    for ix in combinations(range(len(E)), 3):
        if sunflower_triple([E[i] for i in ix]):
            forbidden.append(sum(1 << i for i in ix))
    best = 0
    witness = None
    for mask in range(1 << len(E)):
        size = mask.bit_count()
        if size <= best:
            continue
        if all((mask & triple) != triple for triple in forbidden):
            best = size
            witness = [edges[i] for i in range(len(E)) if (mask >> i) & 1]
    return best, witness


def square_code(q):
    """Rows v_t with v_t[a] == (t-a)^2 mod q; q must be odd prime."""
    return [tuple(((t - a) ** 2) % q for a in range(q)) for t in range(q)]


def check_square_code(q, power=1):
    base = square_code(q)
    code = [tuple(z for row in choice for z in row)
            for choice in product(base, repeat=power)]
    assert len(code) == q ** power
    assert len(set(code)) == len(code)
    n = q * power
    # Every pair agrees somewhere (equivalently: uniform sets intersect).
    for x, y in combinations(code, 2):
        assert any(x[i] == y[i] for i in range(n))
    # Each triple has a "cherry" coordinate (exactly two values equal).
    for x, y, z in combinations(code, 3):
        assert any(len({x[i], y[i], z[i]}) == 2 for i in range(n))
    max_fiber = max(Counter(row[i] for row in code).most_common(1)[0][1]
                    for i in range(n))
    assert max_fiber * q <= 2 * len(code)
    return len(code), n, max_fiber, len(code)


def check_recursive_ten_family():
    # Base case P: ten triples on six vertices, exactly five memberships per point.
    raw = ('012', '015', '023', '034', '045',
           '124', '134', '135', '235', '245')
    P = [frozenset(map(int, w)) for w in raw]
    assert all(a & b for a, b in combinations(P, 2))
    assert not any(sunflower_triple(t) for t in combinations(P, 3))
    assert Counter(x for w in P for x in w) == Counter({i: 5 for i in range(6)})
    print('10-triple base family: intersecting, 3-sunflower-free, point frequency 1/2: PASS')
    for t in range(1, 6):
        n = 3 ** t
        count_exp = (n - 1) // 2
        print(f't={t}: rank={n}, number of members=10^{count_exp}, '
              f'point frequency=1/{2**t}')


def ordered_bell_recurrence(nmax=6):
    # Independent-class upper bound for the intersecting quantity J(n).
    a = [1]
    for n in range(1, nmax + 1):
        a.append(sum(comb(n, d) * a[d] for d in range(n)))
    print('ordered Bell upper bounds J(0..6):', a)
    assert a == [1, 1, 3, 13, 75, 541, 4683]


def main():
    best, witness = max_graph_sunflower_free(6)
    print('n=2, graphs on six vertices: maximum sunflower-free edges =', best)
    print('  example:', witness)
    assert best == 6
    check_recursive_ten_family()
    ordered_bell_recurrence()
    for q, power in [(3, 1), (5, 1), (7, 1), (11, 1),
                     (3, 3), (5, 2)]:
        m, n, top, total = check_square_code(q, power)
        print(f'q={q}, power={power}, size={m}, rank={n}, '
              f'maximum point frequency={top}/{total} <= 2/{q}: PASS')
    print('All finite checks passed. Infinite results require the written proofs.')


if __name__ == '__main__':
    main()
