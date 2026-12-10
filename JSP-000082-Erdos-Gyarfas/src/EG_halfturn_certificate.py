#!/usr/bin/env python3
"""Central-half-turn dihedral quotient certificate (pure Python 3).

Mathematical input: G/M = D_{2m}, S=(h,a,b) with h=r^(m/2),
a=t, b=r^s t and gcd(s,m/2)=1; M is abelian.
For m>=6 the quotient has disjoint h-a squares A, P A P^-1,
connected by a 4-edge simple path P.  Hence a lifted cycle of
length 4,16 or32 exists, by the two-square voltage lemma.

The script verifies exact quotient geometry for representative m,s,
checks the concrete order-588 semidirect model (including no 4/8
cycles and an actual 16/32 cycle), and contains genuine input mutations.
The infinite statement follows from the modular-coordinate proof in
EG_halfturn_completion.md, NOT from the finite scan here.

Usage:
    python EG_halfturn_certificate.py
    python EG_halfturn_certificate.py --negative bridge
    python EG_halfturn_certificate.py --negative action
    python EG_halfturn_certificate.py --negative word
    python EG_halfturn_certificate.py --negative m4
Negative modes deliberately exit with status 2.
"""
import argparse
from collections import deque
from math import gcd

A = 'haha'
P = 'bhab'
rev = lambda w: w[::-1]    # all letters denote involutions
W32 = A + P + A + rev(P) + rev(A) + P + rev(A) + rev(P)
W16_equal = A + P + rev(A) + rev(P)
W16_opposite = A + P + A + rev(P)


def quotient_mul(x, y, m):
    k, e = x
    j, f = y
    return ((k + (j if e == 0 else -j)) % m, e ^ f)


def quotient_path(word, m, s, start=(0, 0)):
    gens = {'h': (m // 2, 0), 'a': (0, 1), 'b': (s, 1)}
    v = start
    out = [v]
    for ch in word:
        v = quotient_mul(v, gens[ch], m)
        out.append(v)
    return out


def bridge_geometry(m, s, path=P):
    first = quotient_path(A, m, s)
    bridge = quotient_path(path, m, s)
    second = quotient_path(A, m, s, bridge[-1])
    f, g = set(first[:-1]), set(second[:-1])
    interior = set(bridge[1:-1])
    return (first[0] == first[-1]
            and second[0] == second[-1]
            and len(f) == len(g) == 4
            and len(set(bridge)) == 5
            and not f.intersection(g)
            and not interior.intersection(f | g))


def quotient_checks():
    for m in range(6, 82, 2):
        for s in range(1, m):
            if gcd(s, m // 2) == 1:
                assert bridge_geometry(m, s), (m, s)
                assert quotient_path(W32, m, s)[-1] == (0, 0)
    for m in (6, 8, 10, 14, 20, 40):
        d = m // 2
        for s in range(1, m):
            if gcd(s, d) != 1:
                continue
            row0 = [0, d, s + d, 2 * s, 2 * s + d]
            row1 = [0, d, s, s + d, 2 * s, 2 * s + d]
            assert len({z % m for z in row0}) == 5
            assert len({z % m for z in row1}) == 6
    assert len(W32) == 32 and len(W16_equal) == len(W16_opposite) == 16
    for word in (W32, W16_equal, W16_opposite):
        assert all(word[i] != word[(i + 1) % len(word)]
                   for i in range(len(word))), word
    print('PASS quotient geometry m=6,8,...,80; all generating s')
    print('PASS symbolic vertex row patterns; 32/16 words reduced')
    print('W32 =', W32)
    print('W16(U=V) =', W16_equal)
    print('W16(U=-V) =', W16_opposite)


def model(p=7, rotate=(3, 5), reflect_swap=True):
    # G=F_p^2 semidirect D_12, r acts diag(rotate),
    # t swaps the two vector coordinates.
    def act(q, v):
        k, e = q
        x, y = v
        if e and reflect_swap:
            x, y = y, x
        return ((pow(rotate[0], k, p) * x) % p,
                (pow(rotate[1], k, p) * y) % p)

    def mult(x, y):
        vx, qx = x[:2], x[2:]
        vy, qy = y[:2], y[2:]
        w = act(qx, vy)
        u = quotient_mul(qx, qy, 6)
        return ((vx[0] + w[0]) % p, (vx[1] + w[1]) % p, *u)

    identity = (0, 0, 0, 0)
    generators = {'h': (0, 0, 3, 0),
                  'a': (1, p - 1, 0, 1),
                  'b': (1, 2, 1, 1)}
    return identity, generators, mult, act


def group_path(word, gens, mult, start):
    result = [start]
    for c in word:
        result.append(mult(result[-1], gens[c]))
    return result


def is_simple_cycle(word, gens, mult, start):
    path = group_path(word, gens, mult, start)
    return path[-1] == start and len(set(path[:-1])) == len(word)


def search_cycle(k, gens, mult, identity):
    # Exhaustive rooted simple-cycle DFS; Cayley transitivity makes
    # rooted and unrooted existence equivalent.
    def walk(v, used, last, word):
        if len(word) == k:
            return word if v == identity else None
        for ch, g in gens.items():
            if ch == last:
                continue
            w = mult(v, g)
            if w == identity:
                if len(word) + 1 == k:
                    return word + ch
            elif w not in used:
                got = walk(w, used | {w}, ch, word + ch)
                if got is not None:
                    return got
        return None
    return walk(identity, {identity}, '', '')


def real_model_checks():
    identity, gens, mult, act = model()
    assert all(mult(g, g) == identity for g in gens.values())
    assert act((3, 0), (1, 2)) == (6, 5)  # h acts as -I
    seen, q = {identity}, deque([identity])
    while q:
        u = q.popleft()
        for g in gens.values():
            v = mult(u, g)
            if v not in seen:
                seen.add(v)
                q.append(v)
    assert len(seen) == 588, len(seen)
    assert search_cycle(4, gens, mult, identity) is None
    assert search_cycle(8, gens, mult, identity) is None
    example16 = 'hahahabahahahaba'
    assert len(example16) == 16
    assert is_simple_cycle(example16, gens, mult, identity)
    assert is_simple_cycle(W32, gens, mult, identity)
    assert group_path(W32, gens, mult, identity)[-1] == identity
    # The fixed 16-word alternatives do not close here, so 32 is
    # essential for this particular two-square certificate.
    assert not is_simple_cycle(W16_equal, gens, mult, identity)
    assert not is_simple_cycle(W16_opposite, gens, mult, identity)
    print('PASS true |G|=588 group: no 4/8, explicit simple 16,')
    print('     and independently a simple universal 32-cycle')



def small_m4_check():
    # True |G|=200 semidirect product F5^2 rtimes D8:
    # R(x,y)=(-y,x), T(x,y)=(x,-y), so R^2=-I.
    prime, m = 5, 4
    def act(q, vec):
        k, eps = q
        x, y = vec
        if eps:
            y = -y
        for _ in range(k):
            x, y = -y, x
        return x % prime, y % prime
    def mul(x, y):
        v = act(x[2:], y[:2])
        q = quotient_mul(x[2:], y[2:], m)
        return ((x[0] + v[0]) % prime,
                (x[1] + v[1]) % prime, *q)
    identity = (0, 0, 0, 0)
    gens = {'h': (0, 0, 2, 0),
            'a': (0, 1, 0, 1),
            'b': (1, 4, 1, 1)}
    assert all(mul(g, g) == identity for g in gens.values())
    seen, pending = {identity}, deque([identity])
    while pending:
        x = pending.popleft()
        for generator in gens.values():
            y = mul(x, generator)
            if y not in seen:
                seen.add(y)
                pending.append(y)
    assert len(seen) == 200
    assert is_simple_cycle('abababab', gens, mul, identity)
    print('PASS true m=4, |G|=200, T=-I: alternating 8-cycle')


def check_correct_free_reduction():
    # Product of strings in the free product C2*C2*C2:
    # cancellation only of adjacent identical involutions.
    def reduce_word(w):
        st = []
        for c in w:
            if st and st[-1] == c:
                st.pop()
            else:
                st.append(c)
        return ''.join(st)
    x, y = 'ab', 'ac'
    assert reduce_word(x + rev(y) + rev(x) + y) == 'abcabc'
    assert reduce_word(rev(x) + rev(y) + x + y) == 'bacbac'
    print('PASS corrected x=ab, y=ac commutator expansions')



def metabelian_free_word_check():
    # Schreier rewriting of C2*C2*C2: the even-word subgroup K
    # is free on x=ab, y=ac, and a inverts x,y by conjugation.
    # A K-word lies in K'' exactly when all signed edge currents
    # in the universal abelian cover of the 2-loop rose vanish.
    words = [
        'abcabcbacbabacbacabcab',
        'abababcabcbabacbacabcbacbabacabc',
        'abacacbacbcabacbacacbcabcacacabc',
        'abcabcbcacbacbcbcbacbabcbcabcacb',
    ]
    for word in words:
        parity = 0
        x, y = 0, 0
        currents = {}
        for letter in word:
            parity ^= 1
            if letter == 'a':
                continue
            axis = 0 if letter == 'b' else 1
            sign = -1 if parity else 1
            xnew = x + (sign if axis == 0 else 0)
            ynew = y + (sign if axis == 1 else 0)
            edge = (axis, min(x, xnew) if axis == 0 else x,
                    min(y, ynew) if axis == 1 else y)
            currents[edge] = currents.get(edge, 0) + sign
            x, y = xnew, ynew
        assert parity == 0 and (x, y) == (0, 0)
        assert all(value == 0 for value in currents.values()), word
    print('PASS old W22 and three W32 words: integral currents zero in K/K\'\'')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--negative', choices=['bridge', 'action', 'word', 'm4'])
    args = parser.parse_args()
    if args.negative is not None:
        try:
            if args.negative == 'bridge':
                assert bridge_geometry(6, 1, 'bhbb')
            elif args.negative == 'action':
                # Replacing reflection swap with identity destroys trt=r^-1.
                _, _, _, bad_act = model(reflect_swap=False)
                r = (1, 0)
                t = (0, 1)
                v = (1, 2)
                # A R A(v) = R^-1(v) is required.
                lhs = bad_act(t, bad_act(r, bad_act(t, v)))
                rhs = bad_act((5, 0), v)
                assert lhs == rhs, (lhs, rhs)
            elif args.negative == 'word':
                bad = 'a' + W32[1:]
                assert quotient_path(bad, 6, 1)[-1] == (0, 0)
            elif args.negative == 'm4':
                assert bridge_geometry(4, 1)
        except AssertionError:
            print('EXPECTED FAIL: genuine mathematical-input mutation', args.negative)
            return 2
        print('ERROR: bad input passed unexpectedly')
        return 1
    quotient_checks()
    real_model_checks()
    small_m4_check()
    check_correct_free_reduction()
    metabelian_free_word_check()
    print('ALL HALF-TURN CERTIFICATES PASS')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
