#!/usr/bin/env python3
"""Littlewood round 18: exact norm-layer collision certificate.

Standard library only.  This is a *finite consistency checker*; it does not
claim a Littlewood proof, stochastic independence, or any asymptotic count.

Usage:
  python littlewood18_collision_cert.py --self-test
  python littlewood18_collision_cert.py --amax 40 --bmax 40 --nmax 10000
  python littlewood18_collision_cert.py --negative-control  # exits 2
"""
import argparse
import sys
from collections import defaultdict
from decimal import Decimal, localcontext
from math import isqrt

UNITS = {2: (3, 2), 3: (2, 1)}  # norm-one units u+v*sqrt(d)


def nearest_sqrt_multiple(d, n):
    assert d in (2, 3) and n >= 0
    s = isqrt(d*n*n)
    return s + (4*d*n*n >= (2*s+1)**2)


def pell_forward(d, x, n):
    u, v = UNITS[d]
    return u*x + d*v*n, v*x + u*n


def pell_backward(d, x, n):
    u, v = UNITS[d]
    return u*x - d*v*n, -v*x + u*n


def norm_points(d, A, N):
    """Map n -> [(a,x),...] for all x>=0, 1<=n<=N and 0<|x²-dn²|<=A.

    Each orbit has a seed with n <= 4*sqrt(A)+10.  Seed selection uses
    only integer backward-Pell steps, then forward Pell orbits.
    """
    assert d in UNITS and A >= 1 and N >= 1
    M = 4*isqrt(A) + 12
    out = defaultdict(list)
    seen = set()
    for a in range(-A, A+1):
        if a == 0:
            continue
        for n0 in range(M+1):
            val = d*n0*n0 + a
            if val < 0:
                continue
            x0 = isqrt(val)
            if x0*x0 != val:
                continue
            xp, np = pell_backward(d, x0, n0)
            if xp >= 0 and np >= 0:
                continue  # another nonnegative solution is predecessor
            x, n = x0, n0
            while n <= N:
                if n > 0:
                    key = (n, x, a)
                    assert key not in seen, ('duplicate orbit', d, key)
                    seen.add(key)
                    out[n].append((a, x))
                xx, nn = pell_forward(d, x, n)
                assert xx*xx-d*nn*nn == a, ('norm not preserved', a)
                assert nn > n, ('not increasing', d, x, n)
                x, n = xx, nn
    for n in out:
        out[n].sort()
    return dict(out)


def brute_points(d, A, N):
    """Independent finite check (not the collision algorithm)."""
    out = defaultdict(list)
    for n in range(1, N+1):
        for a in range(-A, A+1):
            if a == 0:
                continue
            val = d*n*n + a
            if val < 0:
                continue
            x = isqrt(val)
            if x*x == val:
                out[n].append((a,x))
    return {n: sorted(v) for n,v in out.items()}


def collisions(A, B, N):
    p2 = norm_points(2, A, N)
    p3 = norm_points(3, B, N)
    result = []
    for n in sorted(p2.keys() & p3.keys()):
        for a,x in p2[n]:
            for b,y in p3[n]:
                assert a == x*x-2*n*n
                assert b == y*y-3*n*n
                result.append((n,x,y,a,b,abs(a*b)))
    return result


def verify_direct_product(n, x, y, a, b):
    """Independent 120-digit formula check for a collision.
    Exact acceptance decisions are *never* made using Decimal.
    """
    with localcontext() as ctx:
        ctx.prec = 120
        d2 = Decimal(2).sqrt()
        d3 = Decimal(3).sqrt()
        nn = Decimal(n)
        lhs = nn*abs(Decimal(x)-nn*d2)*abs(Decimal(y)-nn*d3)
        rhs = nn*Decimal(abs(a*b))/((Decimal(x)+nn*d2)*(Decimal(y)+nn*d3))
        if abs(lhs-rhs) > Decimal('1e-90'):
            raise AssertionError((n,x,y,a,b,lhs,rhs,lhs-rhs))
        return lhs


def self_test():
    for d in (2,3):
        for A in (2, 5, 15, 35):
            N = 240
            fast = norm_points(d, A, N)
            slow = brute_points(d, A, N)
            assert fast == slow, (d, A, fast, slow)
    rows = collisions(20,20,800)
    assert (1,1,2,-1,1,1) in rows
    assert (12,17,21,1,9,9) in rows
    for n,x,y,a,b,F in rows:
        verify_direct_product(n,x,y,a,b)
        if F*4 <= n:  # Epsilon <= 1/4, so x,y must be nearest
            assert x == nearest_sqrt_multiple(2,n)
            assert y == nearest_sqrt_multiple(3,n)
    print('POSITIVE CONTROL PASS: Pell-orbit enumeration = independent square test')
    print('POSITIVE CONTROL PASS: n=1, (x,y)=(1,2), norm pair (-1,+1)')
    print('POSITIVE CONTROL PASS: n=12, (x,y)=(17,21), norm pair (+1,+9)')
    print('POSITIVE CONTROL PASS: direct Decimal product = exact norm quotient (120 digits)')
    print('Finite collisions verified:', len(rows))


def negative_control():
    # Deliberately false sign in the real quadratic norm.
    n,x,y=1,1,2
    actual=x*x-2*n*n
    wrong=x*x+2*n*n
    assert actual == -1 and wrong == 3
    print('EXPECTED FAILURE: wrong quadratic norm x^2 + 2 n^2 gives',
          wrong, 'instead of', actual, '; a collision certificate must reject it')
    raise SystemExit(2)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--self-test', action='store_true')
    p.add_argument('--negative-control', action='store_true')
    p.add_argument('--amax', type=int, default=20)
    p.add_argument('--bmax', type=int, default=20)
    p.add_argument('--nmax', type=int, default=1000)
    p.add_argument('--max-print', type=int, default=12)
    p.add_argument('--min-n', type=int, default=1)
    p.add_argument('--eps-num', type=int, default=None, help='Optional |a*b|<=eps_num*n/eps_den filter')
    p.add_argument('--eps-den', type=int, default=1)
    args=p.parse_args()
    if args.negative_control:
        negative_control()
    if args.self_test:
        self_test()
        return
    if min(args.amax,args.bmax,args.nmax,args.eps_den) < 1 or args.min_n < 1:
        p.error('positive bounds required')
    if args.eps_num is not None and args.eps_num <= 0:
        p.error('eps numerator must be positive')
    rows=collisions(args.amax,args.bmax,args.nmax)
    rows=[row for row in rows if row[0] >= args.min_n]
    total_before_filter=len(rows)
    if args.eps_num is not None:
        rows=[row for row in rows if row[5]*args.eps_den <= args.eps_num*row[0]]
    print('Before optional product filter:',total_before_filter)
    print('Exact collision tuples:',len(rows))
    print('Constraints: n>=1, x,y>=0, |a|<=A, |b|<=B, a*b!=0')
    print('Representative rows: (n,x,y,a,b,abs(a*b),nearest)')
    for n,x,y,a,b,F in rows[:args.max_print]:
        verify_direct_product(n,x,y,a,b)
        nearest=(x==nearest_sqrt_multiple(2,n) and
                 y==nearest_sqrt_multiple(3,n))
        print(n,x,y,a,b,F,nearest)

if __name__=='__main__':
    main()
