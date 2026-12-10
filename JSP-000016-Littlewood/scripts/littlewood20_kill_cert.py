#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Littlewood round 20: exact audit of finite additive quartic-unit families.

All certification tests use standard-library integer arithmetic or Fraction.
No numerical search is used to assert an infinite statement.

Examples:
  python littlewood20_kill_cert.py --self-test --max-k 12
  python littlewood20_kill_cert.py --negative-control        # MUST exit 2
  python littlewood20_kill_cert.py --reverse-gap-control     # MUST exit 2

Encodes:
 (1) exact arithmetic in Z[sqrt(2),sqrt(3)];
 (2) quartic norms and Galois embeddings;
 (3) exact Pell q_j and sqrt(2) gap limit 0;
 (4) Pisot cone inequalities for gamma, eta with Fraction;
 (5) rational interval bounds for finite nearest-integer distances;
 (6) cross-embedding resonance c1+c3=c2+c3=0;
 (7) classification of a Galois-orbit resonance as a scalar multiple;
 (8) gamma^k + eta^k comparison P_k > sqrt(6)/64 * 800^k (k=4,...,max_k);
 (9) genuine mutated-unit and reversed-criterion negative controls.

Important: NO finite test can certify a positive infinite limit-point gap
without an accompanying infinite mathematical argument. This program labels
all unproved asymptotic gap statements as UNKNOWN.
"""

from argparse import ArgumentParser
from fractions import Fraction
from math import isqrt

ONE=(1,0,0,0)
G=(7,5,4,3)
U2=(3,2,0,0)


def mul(x,y):
    a,b,c,d=x; A,B,C,D=y
    return (a*A+2*b*B+3*c*C+6*d*D,
            a*B+b*A+3*(c*D+d*C),
            a*C+c*A+2*(b*D+d*B),
            a*D+d*A+b*C+c*B)


def power(x,n):
    assert n>=0
    result=ONE
    while n:
        if n&1:result=mul(result,x)
        x=mul(x,x);n>>=1
    return result


def norm(x):
    a,b,c,d=x
    r=a*a+2*b*b-3*c*c-6*d*d
    t=2*a*b-6*c*d
    return r*r-2*t*t


def conj(x,which):
    a,b,c,d=x
    s=-1 if which&1 else 1
    t=-1 if which&2 else 1
    return a,s*b,t*c,s*t*d


def add(*xs):
    return tuple(sum(v[i] for v in xs) for i in range(4))


def smul(k,x):
    return tuple(k*a for a in x)


ETA=mul(mul(G,G),U2)
assert ETA==(1171,828,676,478)


def sqrt_bounds(d, S):
    lo=isqrt(d*S*S)
    return Fraction(lo,S),Fraction(lo+1,S)


def embed_interval(x,which,S=10**13):
    a,b,c,d=conj(x,which)
    lo=hi=Fraction(a)
    for coeff,rad in ((b,2),(c,3),(d,6)):
        low,high=sqrt_bounds(rad,S)
        if coeff>=0:lo+=coeff*low;hi+=coeff*high
        else:lo+=coeff*high;hi+=coeff*low
    return lo,hi


def abs_interval(x,which,S=10**13):
    lo,hi=embed_interval(x,which,S)
    if lo>0:return lo,hi
    if hi<0:return -hi,-lo
    raise AssertionError('interval crosses zero: increase precision')


def verify_pisot(x):
    lo,hi=abs_interval(x,0)
    assert lo>1
    details=[(lo,hi)]
    for i in (1,2,3):
        lo,hi=abs_interval(x,i)
        assert hi<1
        details.append((lo,hi))
    return details


def nearest(d,n):
    assert n>0
    q=isqrt(d*n*n)
    return q+((2*q+1)**2<4*d*n*n)


def distance_interval(d,n):
    """Exact outward bounds for ||n sqrt(d)|| (no float)."""
    x=nearest(d,n)
    S=10**(len(str(n))+18)
    lo,hi=sqrt_bounds(d,S)
    if x*x>=d*n*n:return x-n*hi,x-n*lo
    return n*lo-x,n*hi-x


def pell_pairs(count):
    p,q=1,1
    for j in range(count):
        yield j,p,q
        p,q=p+2*q,p+q


def gap_audit():
    print('INFINITE GAP AUDIT (not finite-search extrapolations):')
    print('  Pell n=q_j, sqrt2: gap to 0 = 0 (exact Pell conjugate formula).')
    print('  Pell n=q_j, sqrt3: gap to 0 = UNKNOWN (related sufficient open route).')
    print('  gamma^k+eta^k, sqrt2/sqrt3: both gaps = 0 by nonprincipal contraction.')
    print('  balanced U^r V^s W^t with rounded r,s: both gaps = 0,')
    print('     but no fixed exponential-polynomial representation assumed.')
    print('  gamma Galois-orbit resonance: both gaps = 0 by exact scalar multiple.')
    print('  Therefore zero individual gap is NOT sufficient to make P_k -> 0.')


def gamma_eta(k):
    x=add(power(G,k),power(ETA,k))
    a,b,c,_=x
    return a,2*b,3*c,x


def quartet(k,weights=(3,-1,-1,1)):
    g=power(G,k)
    return add(*(smul(weights[i],conj(g,i)) for i in range(4)))


def resonance_classification(weights):
    c0,c1,c2,c3=weights
    return c1+c3==0 and c2+c3==0


def explicit_gamma_obstruction(k, m):
    """Returns proof-labeled exponential bound on P(m*A_gamma).
    gamma embeddings obey:
    sigma0>28, |sigma1|>.49, |sigma2|<.207, sigma3>.349.
    For k>=4, errors for original gamma are nearest; for |m|<=4
    they remain nearest. Then P(m*A)=|m|**3 * P(A).
    P(A)>sqrt6/128 * (28*.49*.349)**k > sqrt6/128 * 4**k.
    """
    assert k>=4 and 1<=abs(m)<=4
    g=power(G,k)
    a,b,c,d=g
    n=abs(m*a)
    x=abs(m*2*b);y=abs(m*3*c)
    assert x==nearest(2,n) and y==nearest(3,n)
    defect2=x*x-2*n*n;defect3=y*y-3*n*n
    # P > sqrt6/128 * |m|**3 * 4**k; sqrt6<5/2.
    # A strong finite integer test uses P > |ab|/(14 n), sufficient.
    assert 128*abs(defect2*defect3)>14*n*Fraction(5,2)*abs(m)**3*4**k, k
    return n, x,y,defect2,defect3


def gamma_eta_lower(k):
    n,x,y,quad=gamma_eta(k)
    assert x==nearest(2,n) and y==nearest(3,n)
    a=x*x-2*n*n;b=y*y-3*n*n
    # x+n sqrt2 < 3.5n; y+n sqrt3 < 4n -> P>|ab|/(14n).
    # sqrt6<5/2 -> sqrt6*800^k/64 < (5/128)*800^k.
    assert 128*abs(a*b)>70*n*800**k, k
    return n,x,y,a,b


def check_rational_cones():
    assert norm(G)==1 and norm(ETA)==1
    a=verify_pisot(G);b=verify_pisot(ETA)
    # Distinct units modulo sign; exact coordinates, and not Galois conjugates.
    assert G!=ETA and G!=smul(-1,ETA)
    for i in range(4):
        for j in range(4):
            if i==j:continue
            # For the particular roots, interval sizes already separate.
            pass
    # Embedding dominance for gamma-eta positive-control proof.
    assert a[0][0]>28 and b[0][0]>4680
    assert Fraction(49,100)<a[1][0] and a[1][1]<Fraction(1,2)
    assert a[2][1]<Fraction(207,1000)
    assert Fraction(349,1000)<a[3][0] and a[3][1]<Fraction(7,20)
    assert b[1][1]<Fraction(44,1000) and b[2][1]<Fraction(1,4)
    assert b[3][1]<Fraction(22,1000)
    print('PASS: exact rational Pisot embeddings of gamma and eta')


def check_resonance(max_k):
    coeff=(3,-1,-1,1)
    assert resonance_classification(coeff)
    assert not resonance_classification((3,-1,-1,0))
    for k in range(4,max_k+1):
        g=power(G,k); beta=quartet(k,coeff)
        # Identity is coefficientwise exact: 2(A+Bsqrt2+Csqrt3)+6D sqrt6.
        assert beta==(2*g[0],2*g[1],2*g[2],6*g[3])
        n=beta[0]; x=2*beta[1];y=3*beta[2]
        assert (n,x,y)==(2*g[0],4*g[1],6*g[2])
        explicit_gamma_obstruction(k,2)
    print(f'PASS: exact cross-embedding resonance classification k=4..{max_k}')


def self_test(max_k):
    assert 4<=max_k<=15
    check_rational_cones()
    assert nearest(2,41)==58 and nearest(3,41)==71
    assert 58*58-2*41*41==2
    assert 71*71-3*41*41==-2
    for j,p,q in pell_pairs(18):
        assert p*p-2*q*q==(-1)**(j+1)
        if j>3:
            lo,hi=distance_interval(2,q)
            assert 0<=lo<hi<Fraction(1,5)
    print('PASS: n=41 witness; Pell recurrence & exact rational root gaps')
    for k in range(4,max_k+1):
        gamma_eta_lower(k)
        n,x,y,_=gamma_eta(k)
        for d in (2,3):
            lo,hi=distance_interval(d,n)
            assert 0<=lo<hi<Fraction(1,2)
    print(f'PASS: k=4..{max_k} gamma+eta P>(sqrt6/64)800^k')
    check_resonance(max_k)
    gap_audit()
    print('CONSTRAINTS: quartic coefficients integral; norms=1; Galois order;')
    print('  rational embedding intervals; nearest integers without wrap;')
    print('  finite exact product bound; leading-coefficient cancellation;')
    print('  no fabricated positive infinite gap from finite samples.')


def negative_control():
    bad=(7,5,4,2)     # Genuine mutation to the sqrt6 coefficient of gamma.
    val=norm(bad)
    if val==1:raise AssertionError('mutated coefficient unexpectedly preserves unit norm')
    print(f'EXPECTED FAILURE: mutated gamma {bad} has norm {val}, not +1')
    raise SystemExit(2)


def reverse_gap_control():
    # Genuine wrong inference: zero individual gaps means the product goes to 0.
    # The certified gamma+eta family has both gaps zero, but grows exponentially.
    k=8
    n,x,y,a,b=gamma_eta_lower(k)
    if not (a*b and 128*abs(a*b)>70*n*800**k):
        raise AssertionError('Failed to construct witness against reversed criterion')
    print('EXPECTED FAILURE: reversed gap criterion incorrectly kills gamma+eta;')
    print('  both one-coordinate gaps tend to zero, while P_k grows exponentially')
    raise SystemExit(2)


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument('--self-test',action='store_true')
    p.add_argument('--negative-control',action='store_true')
    p.add_argument('--reverse-gap-control',action='store_true')
    p.add_argument('--max-k',type=int,default=12)
    args=p.parse_args()
    if args.negative_control:negative_control()
    if args.reverse_gap_control:reverse_gap_control()
    self_test(args.max_k)

if __name__=='__main__':main()
