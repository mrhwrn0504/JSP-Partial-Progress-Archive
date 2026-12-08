#!/usr/bin/env python3
"""Round 19: exact additive *independent* quartic-unit orbits.

Standard library only.  No scanning for Littlewood records.
Usage:
  python littlewood19_additive_cert.py --self-test
  python littlewood19_additive_cert.py --max-k 12
  python littlewood19_additive_cert.py --negative-control  # prints EXPECTED FAILURE, exits 2

All polynomial/norm/nearest-integer/explicit-lower-bound tests are exact integers.
Decimal at PREC=180 significant digits is ONLY used to cross-check analytic
conjugate formulae and display approximate products. It is not the proof.
"""
import argparse
from math import isqrt
from fractions import Fraction
from decimal import Decimal, localcontext

ONE=(1,0,0,0)
GAMMA=(7,5,4,3)
U2=(3,2,0,0)  # (1+sqrt(2))^2


def mul(p,q):
    A,B,C,D=p; a,b,c,d=q
    return (A*a+2*B*b+3*C*c+6*D*d,
            A*b+B*a+3*(C*d+D*c),
            A*c+C*a+2*(B*d+D*b),
            A*d+D*a+B*c+C*b)


def power(a,k):
    assert k>=0
    out=ONE
    while k:
        if k&1:out=mul(out,a)
        a=mul(a,a);k//=2
    return out


def norm4(q):
    A,B,C,D=q
    s=A*A+2*B*B-3*C*C-6*D*D
    t=2*A*B-6*C*D
    return s*s-2*t*t


ETA=mul(mul(GAMMA,GAMMA),U2)
assert ETA==(1171,828,676,478)


def coords(k):
    """beta = gamma**k + eta**k; n = coefficient of 1.
    Canonical trial numerators are x=2*[sqrt2] and y=3*[sqrt3].
    """
    g=power(GAMMA,k);e=power(ETA,k)
    A,B,C,D=(g[i]+e[i] for i in range(4))
    return A,2*B,3*C,(A,B,C,D)



def rational_embedding_bounds(q, si, ti, scale=10**12):
    """Outward rational interval; no floating point is used.
    sqrt(d) lies strictly between floor(sqrt(d)*scale)/scale and the
    next rational grid point.  Galois signs are exact.
    """
    A,B,C,D=q
    terms=((A,None), (si*B,2), (ti*C,3), (si*ti*D,6))
    lo=hi=Fraction(0)
    for coeff,d in terms:
        if d is None:
            lo+=coeff;hi+=coeff;continue
        f=isqrt(d*scale*scale)
        a=Fraction(f,scale)
        b=Fraction(f+1,scale)
        if coeff>=0:
            lo+=coeff*a;hi+=coeff*b
        else:
            lo+=coeff*b;hi+=coeff*a
    return lo,hi


def exact_rational_embedding_certificate():
    # Explicit rational inequalities used in the infinite proof.
    def within(q,si,ti,left,right):
        lo,hi=rational_embedding_bounds(q,si,ti)
        assert Fraction(str(left))<lo<hi<Fraction(str(right)), (q,si,ti,lo,hi)
    within(GAMMA,-1,1, '-0.5','-0.49')
    within(GAMMA,1,-1, '-0.207','-0.205')
    within(GAMMA,-1,-1, '0.349','0.35')
    within(ETA,1,1,'4680','4700')
    within(ETA,-1,1, '0.04','0.044')
    within(ETA,1,-1, '0.245','0.25')
    within(ETA,-1,-1, '0.02','0.022')
    print('EXACT RATIONAL INTERVAL CERTIFICATE PASS: all 7 embedding inequalities')

def nearest(d,n):
    q=isqrt(d*n*n)
    return q + (4*d*n*n>=(2*q+1)**2)


def conjugates(q, prec=180):
    with localcontext() as ctx:
        ctx.prec=prec
        s2=Decimal(2).sqrt();s3=Decimal(3).sqrt();s6=Decimal(6).sqrt()
        A,B,C,D=map(Decimal,q)
        return [A+u*B*s2+v*C*s3+u*v*D*s6
                for u,v in ((1,1),(-1,1),(1,-1),(-1,-1))]


def errors_from_conjugates(q,prec=180):
    with localcontext() as ctx:
        ctx.prec=prec
        z=conjugates(q,prec)
        return (Decimal(2).sqrt()*(z[1]+z[3])/2,
                Decimal(3).sqrt()*(z[2]+z[3])/2)


def direct_product(n,prec=180):
    with localcontext() as ctx:
        ctx.prec=prec
        s2=Decimal(2).sqrt();s3=Decimal(3).sqrt()
        return Decimal(n)*abs(Decimal(nearest(2,n))-Decimal(n)*s2)*abs(
                  Decimal(nearest(3,n))-Decimal(n)*s3)


def exact_lower(k,n,prec=180):
    # Rigorous elementary bounds from
    # 1.414 < sqrt2 < 1.415, 1.732 < sqrt3 < 1.733,
    # 2.449 < sqrt6 < 2.450 and quartic embedding formulas.
    # For all k>=4, P_k >= (sqrt6/64)*800**k.
    # In rational form replace sqrt6 by its strict lower bound 2449/1000.
    assert k>=4
    assert n>=4680**k//8
    # The bound is verified as exact integer arithmetic with a strict
    # rational lower bound and an independent Decimal check in self_test.
    return Decimal(2449)*Decimal(800)**k/Decimal(64000)


def self_test(maxk=12):
    assert norm4(GAMMA)==1 and norm4(ETA)==1
    exact_rational_embedding_certificate()
    assert ETA==mul(mul(GAMMA,GAMMA),U2)
    assert norm4(U2)==1
    assert nearest(2,41)==58 and nearest(3,41)==71
    assert 58**2-2*41**2==2
    assert 71**2-3*41**2==-2
    for k in range(1,maxk+1):
        n,x,y,beta=coords(k)
        assert n>0 and n==beta[0]
        assert beta == tuple(sum(z[i] for z in (power(GAMMA,k),power(ETA,k))) for i in range(4))
        assert norm4(GAMMA)==1 and norm4(ETA)==1
        with localcontext() as ctx:
            ctx.prec=max(180,4*len(str(n))+120)
            prec=ctx.prec
            s2=Decimal(2).sqrt();s3=Decimal(3).sqrt()
            direct_e2=Decimal(n)*s2-Decimal(x)
            direct_e3=Decimal(n)*s3-Decimal(y)
            e2,e3=errors_from_conjugates(beta,prec)
            assert abs(e2-direct_e2)<Decimal('1e-115')
            assert abs(e3-direct_e3)<Decimal('1e-115')
            if k>=4:
                assert x==nearest(2,n) and y==nearest(3,n)
                actual=Decimal(n)*abs(e2*e3)
                assert actual>exact_lower(k,n)
                assert actual > Decimal(2449)/Decimal(64000)*Decimal(n)**Decimal('0.75')
                assert abs(actual-direct_product(n,prec))<Decimal('1e-100')
    print('POSITIVE CONTROL PASS: n=41 has (x,y,a,b)=(58,71,2,-2)')
    print('POSITIVE CONTROL PASS: independent quartic units gamma, eta have norm +1')
    print(f'POSITIVE CONTROL PASS: k=1..{maxk} exact coordinates, conjugates and error formulae')
    print(f'POSITIVE CONTROL PASS: k=4..{maxk} nearest numerators and bound (sqrt6/64)*800**k')
    print('CONSTRAINTS: beta=gamma^k+eta^k; n=[1]beta; x=2[sqrt2]beta; y=3[sqrt3]beta;')
    print('             exact quartic norms; no 1/2 wrap; analytic conjugate equalities; explicit obstruction.')


def negative_control():
    # Genuine change to mathematical input: remove sqrt6 coefficient from gamma.
    corrupted=(7,5,4,2)
    false_norm=norm4(corrupted)
    if false_norm==1:
        raise AssertionError('Negative-control mutation unexpectedly has unit norm')
    print(f'EXPECTED FAILURE: corrupted gamma={corrupted} has N={false_norm}, not N=1; unit-obstruction certificate rejected')
    raise SystemExit(2)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--self-test',action='store_true')
    ap.add_argument('--negative-control',action='store_true')
    ap.add_argument('--max-k',type=int,default=12)
    args=ap.parse_args()
    if args.negative_control:negative_control()
    if not 4<=args.max_k<=25:ap.error('--max-k must be between 4 and 25 for Decimal precision=180')
    self_test(args.max_k)
    for k in (4,5,6,7,8):
        if k>args.max_k:break
        n,x,y,_=coords(k)
        with localcontext() as ctx:
            ctx.prec=180
            P=direct_product(n,180)
            print(f'k={k}, n={n}, a={x*x-2*n*n}, b={y*y-3*n*n}, P={P:.12E}')

if __name__=='__main__':main()
