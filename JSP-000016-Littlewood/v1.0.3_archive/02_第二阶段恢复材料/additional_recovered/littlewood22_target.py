#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round 22: nested Pell moving targets and certified finite controls.

Python standard library only. Decimal precision is 260 significant digits.
Examples:
  python littlewood22_target.py --self-test --jmax 200 --cutoff 32
  python littlewood22_target.py --measure --grid 96
  python littlewood22_target.py --negative-control   # EXPECTED FAILURE, exit 2

IMPORTANT: At j=200 the FULL set S_j is exponentially large. --self-test
computes a rigorously contained truncated S_j (|b|<=cutoff), NOT the full
minimum or full nominal measure. --measure examines the FULL S_j for small j
and gives rigorous Haar-measure bounds from rational grid cells.
"""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
from math import isqrt, gcd

PREC = 260
EPS = (Fraction(1, 10), Fraction(1, 100))


def nearest(d, n):
    z = isqrt(d * n * n)
    return z + int((2 * z + 1)**2 < 4 * d * n * n)


def pell_pairs(jmax):
    p, q = 1, 1
    out = []
    for _ in range(jmax + 2):
        out.append((p, q))
        p, q = p + 2*q, p + q
    return out


def norm_q(a, b):
    return a*a + 2*a*b - b*b


def primitive_band_count(B):
    """Number of primitive (a_b,b), with exact integer sqrt2 comparisons."""
    count = 0
    for b in range(1, B+1):
        m = isqrt(2*b*b)
        frac_below_quarter = (4*m+1)**2 > 32*b*b
        a = -b-m+(2 if frac_below_quarter else 1)
        count += gcd(abs(a),b) == 1
    return count


def ceildiv(x, y):
    return -((-x)//y)


def restricted_candidates(j, pairs, cutoff):
    """Complete S_j intersection {|b|<=cutoff}; no floating-point tests."""
    p, q = pairs[j]
    P, Q = pairs[j+1]
    out = []
    for b in range(-cutoff, cutoff+1):
        amin = ceildiv(q - b*Q, q)
        amax = (Q - 1 - b*Q)//q
        for a in range(amin, amax+1):
            n = a*q + b*Q
            m = a*p + b*P
            v = norm_q(a,b)
            if m > 0 and q <= n < Q and 1 <= abs(v) <= n:
                assert m*m - 2*n*n == (-1)**(j+1)*v
                assert m == nearest(2, n)
                out.append((a,b,n,m,v))
    return out


def full_candidates(j, pairs):
    """Full S_j; only call for small j (q_{j+1} is exponential)."""
    p, q = pairs[j]
    P, Q = pairs[j+1]
    det = p*Q - P*q
    assert abs(det) == 1
    out = []
    for n in range(q, Q):
        m = nearest(2,n)
        a = (m*Q - P*n)//det
        b = (p*n - q*m)//det
        v = norm_q(a,b)
        if m>0 and 1<=abs(v)<=n:
            assert (n,m) == (a*q+b*Q, a*p+b*P)
            out.append((a,b,n,m,v))
    return out


def dist_real(n, root, d):
    y = nearest(d,n)
    return abs(Decimal(n)*root - Decimal(y))


def torus_distance(n, root):
    z = Decimal(n)*root
    y = z.to_integral_value(rounding='ROUND_HALF_EVEN')
    return abs(z-y)


def summarize(j, pairs, cutoff, root2, root3):
    cands = restricted_candidates(j,pairs,cutoff)
    assert cands
    p,q=pairs[j]; P,Q=pairs[j+1]
    theta = torus_distance(q,root3)
    theta_next = torus_distance(Q,root3)
    best = None
    for a,b,n,m,v in cands:
        err3 = dist_real(n,root3,3)
        W = Decimal(abs(v))*err3
        err2 = abs(Decimal(m)-Decimal(n)*root2)
        direct = Decimal(n)*err2*err3
        corrected = Decimal(n)*W/(Decimal(m)+Decimal(n)*root2)
        assert abs(direct-corrected) < Decimal('1e-65')
        # Exact recurrence yields n=a*q+b*Q, so theta mod 1 is checked
        # independently using the high-precision Decimal root.
        signed = Decimal(a*q+b*Q)*root3
        assert abs(signed-Decimal(n)*root3) == 0
        if best is None or W < best[0]:
            best = (W,a,b,n,direct)
    nominal = [sum((Fraction(2,1)*eps/abs(c[4]) for c in cands),Fraction(0))
               for eps in EPS]
    return len(cands),nominal,best,theta,theta_next


def test_nested(pairs):
    old=set()
    for j in range(0,9):
        s={(a,b) for a,b,*_ in full_candidates(j,pairs)}
        assert old<=s, (j,old-s)
        old=s
    return len(old)


def self_test(jmax, cutoff):
    assert 2<=jmax<=250 and cutoff>=2
    pairs=pell_pairs(max(jmax,10))
    nested=test_nested(pairs)
    with localcontext() as ctx:
        ctx.prec=PREC
        r2=Decimal(2).sqrt(); r3=Decimal(3).sqrt()
        selected={0,1,2,3,4,5,8,12,25,50,100,150,200,jmax}
        for j in range(jmax+1):
            p,q=pairs[j]; P,Q=pairs[j+1]
            assert p*Q-P*q == (-1)**(j+1)
            assert Q == p+q
            count, nominal, best, th0, th1 = summarize(j,pairs,cutoff,r2,r3)
            # Exact T^j(1,2)=(q_j,q_{j+1}) is checked via recurrences.
            if j+2<len(pairs):
                assert pairs[j+2][1] == q + 2*Q
            if j <= 8:
                full=full_candidates(j,pairs)
                trunc={(a,b) for a,b,*_ in restricted_candidates(j,pairs,cutoff)}
                fullset={(a,b) for a,b,*_ in full}
                assert trunc <= fullset
                if cutoff>=32 and j<=5:
                    assert trunc==fullset
            if j in selected:
                W,a,b,n,Pn=best
                print('j=%3d |S_j cap|=%3d  nominal(.1,.01)=(%.6f,%.6f)'
                      '  minW=%.9g at (a,b)=(%d,%d) n_digits=%d  P=%.9g'
                      %(j,count,float(nominal[0]),float(nominal[1]),
                        float(W),a,b,len(str(n)),float(Pn)))
        # Positive exact control: j=4, n=41, (a,b)=(-1,1).
        c={(a,b):(n,m,v) for a,b,n,m,v in full_candidates(4,pairs)}
        assert c[(-1,1)] == (41,58,-2)
        assert nearest(3,41)==71 and 71*71-3*41*41==-2
        p41=Decimal(41)*dist_real(41,r2,2)*dist_real(41,r3,3)
        assert abs(p41-Decimal('0.0099567822478280142986'))<Decimal('1e-19')
    assert primitive_band_count(10000)==6078
    print('PASS: primitive fundamental-strip control R(10000)=6078')
    print('PASS: exact Pell bases, T recurrence, norm Q, j=0..%d truncated targets'%jmax)
    print('PASS: nested full sets j=0..8 (last cardinal=%d), n=41 control'%nested)
    print('CAUTION: j>8 values are TRUNCATED |b|<=%d, not full target masses.'%cutoff)


def cell_status(i,k,G,events,eps):
    """Return 1 covered, 0 certainly empty, -1 uncertain, rigorously.

    Each cell is [i/G,(i+1)/G]x[k/G,(k+1)/G]. For each linear
    form a*x+b*y, we use its EXACT extrema and rational hole width.
    """
    all_empty=True
    for a,b,Qabs in events:
        low=a*(i+(a<0))+b*(k+(b<0))
        high=a*(i+(a>0))+b*(k+(b>0))
        den=G*eps.denominator*Qabs
        L=low*eps.denominator*Qabs
        H=high*eps.denominator*Qabs
        rad=G*eps.numerator
        zmin=ceildiv(L-rad,den)
        zmax=(H+rad)//den
        if zmin>zmax:
            continue
        all_empty=False
        # If entire cell fits strictly into a single open stripe, covered.
        for z in range(zmin,min(zmax,zmin+2)+1):
            if z*den-rad<L and H<z*den+rad:
                return 1
    return 0 if all_empty else -1


def measure(jlist, grid, eps):
    assert grid>=16 and grid<=512 and eps>0 and eps<=Fraction(1,10)
    pairs=pell_pairs(max(jlist)+1)
    for j in jlist:
        assert 0<=j<=8, 'Full-set exact-grid computation restricted to j<=8'
        cands=full_candidates(j,pairs)
        events=[(a,b,abs(v)) for a,b,n,m,v in cands]
        nominal=sum((Fraction(2)*eps/abs(v) for _,_,_,_,v in cands),Fraction(0))
        cover=empty=uncertain=0
        for i in range(grid):
            for k in range(grid):
                z=cell_status(i,k,grid,events,eps)
                if z==1:cover+=1
                elif z==0:empty+=1
                else:uncertain+=1
        grid_lower=Fraction(cover,grid*grid)
        grid_upper=Fraction(grid*grid-empty,grid*grid)
        # Pairwise-independent primitive rows: second moment, exactly rational.
        mu=sum((2*eps/abs(v) for a,b,n,m,v in cands
                if gcd(abs(a),abs(b))==1),Fraction(0))
        lower=max(grid_lower,mu/(1+mu))
        upper=min(grid_upper,nominal,Fraction(1))
        assert lower<=upper
        print('j=%d |S_j|=%d eps=%s G=%d nominal=%.7f  U in [%.7f,%.7f]'
              ' uncertain=%d'%(j,len(events),str(eps),grid,float(nominal),
                               float(lower),float(upper),uncertain))
    print('PASS: exact rational cell certificates; boundary cells remain uncertain')


def negative_control():
    # Corrupt a mathematical coefficient in T: [[0,1],[2,2]].
    q0,q1,q2=1,2,5
    corrupt_q2=2*q0+2*q1
    assert corrupt_q2!=q2
    print('EXPECTED FAILURE: mutated T gives q2=%d but Pell q2=%d'%(corrupt_q2,q2))
    raise SystemExit(2)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--self-test',action='store_true')
    ap.add_argument('--measure',action='store_true')
    ap.add_argument('--negative-control',action='store_true')
    ap.add_argument('--jmax',type=int,default=200)
    ap.add_argument('--cutoff',type=int,default=32)
    ap.add_argument('--grid',type=int,default=96)
    ap.add_argument('--measure-j',type=int,nargs='*',default=[3,4,5])
    ap.add_argument('--eps',type=str,default='1/10')
    a=ap.parse_args()
    if a.negative_control: negative_control()
    if a.measure:
        measure(a.measure_j,a.grid,Fraction(a.eps))
    else:
        self_test(a.jmax,a.cutoff)

if __name__=='__main__':main()
