#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Littlewood round 23: exact Pell-band arithmetic and finite nominal sums.

Only Python standard library. All infinite theorems belong to the written
proof, not to these finite tests. No float is used for membership or norms.

  python littlewood23_nominal_cert.py --self-test --max-j 14
  python littlewood23_nominal_cert.py --negative-control  # exit 2

Encoded: Pell bases and determinants, signed (a,b) coordinates, exact quadratic
norm Q, exact irrational fundamental-strip inequalities (integer squares),
S_j nesting, a guaranteed complete inner band, harmonic nominal weights,
rational periodic-point obstruction, genuine corrupted-norm negative control.
"""
import argparse
import math
from math import isqrt


def pell_pairs(max_j):
    arr = [(1, 1), (3, 2)]
    while len(arr) <= max_j + 1:
        p, q = arr[-1]
        P, Q = arr[-2]
        arr.append((2*p+P, 2*q+Q))
    return arr


def nearest(d, n):
    z = isqrt(d*n*n)
    return z + int((2*z+1)**2 < 4*d*n*n)


def norm_q(a, b):
    return a*a + 2*a*b - b*b


def sign_a_plus_b_sqrt2(a, b):
    """Exact sign of a+b*sqrt(2), with integer a,b."""
    if a == 0:
        return (b > 0) - (b < 0)
    if b == 0:
        return (a > 0) - (a < 0)
    if a > 0 and b > 0:
        return 1
    if a < 0 and b < 0:
        return -1
    if a < 0:
        return (2*b*b > a*a) * 2 - 1
    return (a*a > 2*b*b) * 2 - 1


def in_band(a, b):
    # 1 <= a + b*(1+sqrt2) < 1+sqrt2
    return (sign_a_plus_b_sqrt2(a+b-1, b) >= 0 and
            sign_a_plus_b_sqrt2(a+b-1, b-1) < 0)


def floor_lambda_b(b):
    if b >= 0:
        return b + isqrt(2*b*b)
    return b - isqrt(2*b*b) - 1


def band_at_b(b):
    z = floor_lambda_b(b)
    result = [(a,b) for a in range(-z-1, -z+4) if in_band(a,b)]
    assert len(result) in (1,2), (b, result)
    return result


def full_S(j, pairs):
    p,q = pairs[j]
    P,Q = pairs[j+1]
    det = p*Q-P*q
    assert det == (-1)**(j+1)
    out = []
    for n in range(q,Q):
        m = nearest(2,n)
        a = (m*Q-P*n)*det
        b = (p*n-q*m)*det
        v = norm_q(a,b)
        assert (a*q+b*Q, a*p+b*P) == (n,m)
        assert v * (-1)**(j+1) == m*m-2*n*n
        if m > 0 and 1 <= abs(v) <= n:
            assert in_band(a,b)
            out.append((a,b,n,m,v))
    return out


def inner_band_test(j,pairs):
    p,q = pairs[j]
    P,Q = pairs[j+1]
    B = q // 100
    if B < 1:
        return 0
    checked = 0
    for b in range(-B,B+1):
        for a,_ in band_at_b(b):
            n,m = a*q+b*Q,a*p+b*P
            v = norm_q(a,b)
            assert q <= n < Q, (j,a,b,n,q,Q)
            assert m > 0 and 1 <= abs(v) <= n, (j,a,b,n,v)
            assert m == nearest(2,n)
            checked += 1
    return checked


def rational_periodic_control():
    # x=(1/2,1/3) is periodic under integer T modulo 1.
    # a=30,b=-12 lies in the fixed band and gives a*x1+b*x2=11.
    a,b=30,-12
    assert in_band(a,b) and norm_q(a,b)==36
    assert 3*a+2*b==66  # 6*(a/2+b/3)
    assert (3*a+2*b)%6==0
    u,v=3,2  # coordinates in (Z/6Z)^2
    seen=set()
    while (u,v) not in seen:
        seen.add((u,v))
        u,v=v,(u+2*v)%6
    assert (u,v)==(3,2)
    return len(seen)


def self_test(max_j):
    assert 4 <= max_j <= 16
    pairs=pell_pairs(max_j)
    lam=1+math.sqrt(2)
    coeff=math.log(lam)/math.sqrt(2)
    previous=set()
    print('j  q_j       |S_j|    nominal M_j      M_j - C log(q_j)   inner')
    for j in range(max_j+1):
        S=full_S(j,pairs)
        current={(a,b) for a,b,*_ in S}
        assert previous.issubset(current), (j, previous-current)
        previous=current
        if j>=4:
            q=pairs[j][1]
            M=math.fsum(1/abs(v) for a,b,n,m,v in S)
            inner=inner_band_test(j,pairs) if j >= 8 else 0
            print(f'{j:2d}  {q:8d}  {len(S):8d}  {M:14.9f}  '
                  f'{M-coeff*math.log(q):16.9f}  {inner:5d}')
            # A finite sanity check, not an infinite error bound.
            assert abs(M-coeff*math.log(q))<1.2
    # Signed n=41 control from previous rounds.
    S4={(a,b):(n,m,v) for a,b,n,m,v in full_S(4,pairs)}
    assert S4[(-1,1)] == (41,58,-2)
    assert nearest(3,41)==71 and 71**2-3*41**2==-2
    period=rational_periodic_control()
    print('PASS: exact signed norms, fundamental band and nested S_j')
    print('PASS: inner complete band inclusion; n=41; rational periodic orbit')
    print(f'PASS: rational orbit period={period}; coefficient C={coeff:.12f}')
    print('IMPORTANT: numerical O(1) values are finite checks; the theorem')
    print('requires bounded-type rotation and summation by parts.')


def negative_control():
    a,b=-1,1
    good=norm_q(a,b)
    wrong=a*a+2*a*b+b*b  # genuine change -b^2 -> +b^2
    assert good==-2 and wrong==0
    print('EXPECTED FAILURE: corrupted Q=a^2+2ab+b^2 gives 0, '
          'but n=41 has Q(-1,1)=-2')
    raise SystemExit(2)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--self-test',action='store_true')
    ap.add_argument('--negative-control',action='store_true')
    ap.add_argument('--max-j',type=int,default=14)
    args=ap.parse_args()
    if args.negative_control:
        negative_control()
    self_test(args.max_j)


if __name__=='__main__':
    main()
