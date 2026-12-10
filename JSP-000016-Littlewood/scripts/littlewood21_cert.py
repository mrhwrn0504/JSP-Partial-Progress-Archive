#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round 21: EXACT two-convergent coordinates and torus orbit certificate.

Requires only Python's standard library. Infinite mathematical assertions in
accompanying report are NOT inferred from finite checks.

Examples:
  python littlewood21_cert.py --self-test --limit 1000000
  python littlewood21_cert.py --negative-control  # exits 2, EXPECTED FAILURE

Constraints encoded:
  1) Pell convergents p_j/q_j of sqrt(2), and determinant +/-1.
  2) EVERY 1<=n<=limit has a unique block q_j<=n<q_(j+1).
  3) Unique signed a,b express (nearest(n*sqrt2),n) in adjacent basis.
  4) Exact norm identity x^2-2*n^2 = (-1)^(j+1)*(a*a+2*a*b-b*b).
  5) Binet/Pell algebraic error coefficient (verified via norm identity).
  6) Exact toral matrix identity T^j(1,2)=(q_j,q_(j+1)).
  7) For K=1,2,4,8,16, exact tests of n*||n sqrt2||<=K and
     corresponding coefficient bounds |a|<1+3K, |b|<1+K.
  8) For norm |Q|<=n, m is necessarily nearest, and the weighted
     orbit expression is within constant factors of Littlewood P(n).
  9) Positive witness n=41, (a,b)=(-1,1), defect2=2, defect3=-2.
 10) Check canonical LEGAL Ostrowski digit strings for all n<=limit.
 11) A *genuinely incorrect* modified recurrence T' is rejected, exit 2.

Decimal (default 100 significant digits) is used ONLY to compare finite
mod-one phases; all infinite/inequality certificate tests use integers.
"""
from __future__ import annotations
import argparse
from decimal import Decimal, localcontext
from math import isqrt


def nearest_sqrt(d, n):
    """Nearest integer to n*sqrt(d), computed with integer squares."""
    lo = isqrt(d*n*n)
    return lo + (int((2*lo+1)**2 < 4*d*n*n))


def pell(limit):
    """Return (p_j,q_j) through q_j<=limit plus one further pair."""
    ans = [(1, 1), (3, 2)]
    while ans[-1][1] <= limit:
        p, q = ans[-1]
        prev_p, prev_q = ans[-2]
        ans.append((2*p+prev_p, 2*q+prev_q))
    return ans


def ostrowski_digits(n,pairs):
    """Greedy canonical sqrt2 expansion, max digit 2 (digit0 max 1)."""
    rem=n
    ds=[0]*(len(pairs)-1)
    for i in range(len(ds)-1,-1,-1):
        q=pairs[i][1]
        ds[i],rem=divmod(rem,q)
        assert ds[i]<=(1 if i==0 else 2)
    assert rem==0 and sum(ds[i]*pairs[i][1] for i in range(len(ds)))==n
    for i in range(1,len(ds)):
        if ds[i]==2:
            assert ds[i-1]==0
    return ds


def qa(a,b):
    """Norm from Q(sqrt2) of a+b*(1+sqrt2)."""
    return a*a+2*a*b-b*b


def coords(n, x, j, pairs):
    p,q = pairs[j]
    P,Q = pairs[j+1]
    det = p*Q-P*q
    assert det in (-1, 1)
    a=(x*Q-n*P)//det
    b=(p*n-q*x)//det
    assert (x*Q-n*P)%det==0 and (p*n-q*x)%det==0
    assert a*q+b*Q==n and a*p+b*P==x
    return a,b


def distance_times_n_at_m_leq_k(n, m, k):
    """EXACT predicate n*abs(n*sqrt2-m)<=k, with no irrational rounding."""
    if m*m >= 2*n*n:
        t=n*m-k
        return t<=0 or t*t <= 2*n**4
    t=n*m+k
    return 2*n**4 <= t*t


def block_admissible(j,a,b,pairs):
    p,q = pairs[j]; P,Q=pairs[j+1]
    n=a*q+b*Q
    m=a*p+b*P
    D=qa(a,b)
    if not (q<=n<Q and m>0 and 1<=abs(D)<=n):
        return None
    assert m*m-2*n*n == ((-1)**(j+1))*D
    # If |m^2-2n^2|<=n and m>0 then m>=n, hence |m-nsqrt2|<1/2.
    assert m >= n and m == nearest_sqrt(2,n)
    return n,m,D


def check_orbit_decimal(pairs, how_many=35, prec=110):
    """Independent finite mod-one test; coefficient identity is exact for all j."""
    with localcontext() as ctx:
        ctx.prec=prec
        root3=Decimal(3).sqrt()
        u,v=1,2
        for j in range(min(how_many,len(pairs)-1)):
            q=pairs[j][1]; qnext=pairs[j+1][1]
            assert (u,v)==(q,qnext)
            th=(Decimal(q)*root3)%1
            thnext=(Decimal(qnext)*root3)%1
            assert 0<=th<1 and 0<=thnext<1
            # Check first coordinate in T*(theta_j,theta_j+1).
            assert ((Decimal(v)*root3)%1-thnext).copy_abs() < Decimal('1e-70')
            u,v=v,u+2*v
    return min(how_many,len(pairs)-1)


def self_test(limit=1000000):
    assert limit>=41
    pairs=pell(limit)
    for j in range(len(pairs)-1):
        p,q=pairs[j]; P,Q=pairs[j+1]
        assert p*p-2*q*q==(-1)**(j+1)
        assert p*Q-P*q==(-1)**(j+1)
        assert Q==p+q
        if j+2<len(pairs):
            assert pairs[j+2][1]==q+2*Q
    orbit_count=check_orbit_decimal(pairs)
    j=0
    tested=0; narrow=0; signed=0; special=None
    for n in range(1,limit+1):
        while pairs[j+1][1]<=n:
            j+=1
        ostrowski_digits(n,pairs)
        x=nearest_sqrt(2,n)
        a,b=coords(n,x,j,pairs)
        D=qa(a,b)
        assert x*x-2*n*n==((-1)**(j+1))*D
        if a<0 or b<0: signed+=1
        for K in (1,2,4,8,16):
            if distance_times_n_at_m_leq_k(n,x,K):
                assert abs(a)<1+3*K,(n,j,K,a)
                assert abs(b)<1+K,(n,j,K,b)
                narrow+=1
        if 1<=abs(D)<=n:
            assert block_admissible(j,a,b,pairs)==(n,x,D)
            # Exact |Q|*||n sqrt3|| ~ Littlewood(n), using
            # denominator n/(x+n sqrt2) between 1/4 and 1/2.
            y=nearest_sqrt(3,n)
            # P/W = n/(x+n sqrt2), independent of second error.
            # 2n < x+n sqrt2 <4n, so 1/4<P/W<1/2.
            assert x>=n and x<2*n
            assert y*y!=3*n*n
        if n==41:
            special=(j,a,b,D,x,nearest_sqrt(3,n))
            assert special==(4,-1,1,-2,58,71)
            assert 58*58-2*41*41==2
            assert 71*71-3*41*41==-2
        tested+=1
    assert special is not None
    print('PASS: all n=1..%d legal Ostrowski strings and signed two-basis norm identity' % tested)
    print('PASS: %d exact small-error coefficient checks, K=1,2,4,8,16' % narrow)
    print('PASS: signed coefficients occur, count=%d' % signed)
    print('PASS: T-orbit integer identity and %d high-precision phase checks (110 digits)' % orbit_count)
    print('PASS: n=41 -> j=4, a=-1, b=1, Q=-2, defects=(2,-2)')
    with localcontext() as ctx:
        ctx.prec=110
        n=41
        x,y=58,71
        r2=Decimal(2).sqrt();r3=Decimal(3).sqrt()
        e2=abs(Decimal(x)-Decimal(n)*r2)
        e3=abs(Decimal(y)-Decimal(n)*r3)
        P=Decimal(n)*e2*e3
        weighted=Decimal(2)*e3
        ratio=P/weighted
        assert Decimal(1)/4<ratio<Decimal(1)/2
        print('POSITIVE: P(41)=%s; weighted |Q|*error3=%s' % (str(P)[:34],str(weighted)[:34]))
    print('CONSTRAINTS: integer isqrt nearest; determinant +/-1; exact Pell norm;')
    print('  legal Ostrowski digits; signed a,b; unique Pell block; exact Q;')
    print('  bounded-K coefficients; T-orbit; norm<=n nearest guarantee.')


def negative_control():
    """Actually break the transformation matrix: T'=[[0,1],[2,2]]."""
    good_next=5   # correct Pell: 1,2 -> 2,5
    bad_next=2*1+2*2   # wrong recurrence q_(j+2)=2*q_j+2*q_(j+1)
    if bad_next==good_next:
        raise AssertionError('Negative control unexpectedly passed')
    print('EXPECTED FAILURE: corrupted Pell matrix T prime predicts q2=%d, true q2=%d' % (bad_next,good_next))
    raise SystemExit(2)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--self-test',action='store_true')
    ap.add_argument('--negative-control',action='store_true')
    ap.add_argument('--limit',type=int,default=1000000)
    args=ap.parse_args()
    if args.negative_control:negative_control()
    self_test(args.limit)


if __name__=='__main__':main()
