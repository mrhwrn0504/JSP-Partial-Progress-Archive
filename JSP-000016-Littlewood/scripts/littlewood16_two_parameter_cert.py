#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Littlewood (sqrt2,sqrt3), round 16.

Standard-library-only, exact integer/rational certificate for Pell multiples.

Normal use:
 python littlewood16_two_parameter_cert.py --self-test --jmax 100 --kmax 32
Intentionally invalid generalization (EXPECTED FAILURE; exit status 2):
 python littlewood16_two_parameter_cert.py --negative-control
"""
import argparse
import math
from fractions import Fraction


def nearest_sqrt_d(n: int, d: int) -> int:
    """Nearest integer to n*sqrt(d), comparing squares only."""
    if n < 0 or d < 1:
        raise ValueError('n>=0, d>=1 required')
    target = d*n*n
    floor = math.isqrt(target)
    if 4*target > (2*floor+1)**2:
        return floor+1
    return floor


def pell_pairs(jmax: int):
    """(j,p_j,q_j) with p_j+q_j sqrt2=(1+sqrt2)^(j+1)."""
    p, q = 1, 1
    for j in range(jmax+1):
        yield j,p,q
        p,q = p+2*q,p+q


def sqrt3_distance_less(n: int, numerator: int, denominator: int) -> bool:
    """Exact strict comparison ||n*sqrt3|| < numerator/denominator."""
    assert n>=1 and numerator>=0 and denominator>=1
    m = nearest_sqrt_d(n, 3)
    # (m - numerator/denominator) < n sqrt(3) < (m + numerator/denominator)
    lower = m*denominator - numerator
    upper = m*denominator + numerator
    low_ok = lower <= 0 or lower*lower < 3*(n*denominator)**2
    high_ok = 3*(n*denominator)**2 < upper*upper
    return low_ok and high_ok


def weighted_hit(q: int, k: int, numerator: int, denominator: int) -> bool:
    """k^2 ||k*q*sqrt3|| < numerator/denominator, strictly."""
    return sqrt3_distance_less(k*q, numerator, denominator*k*k)


def no_wrap(p: int, q: int, k: int) -> bool:
    """k*|q sqrt2-p| < 1/2, exact check without irrational arithmetic.
    Pell cases: the difference lies between zero and 1/2 exactly iff
    (k*p-1/2)^2 < 2(k*q)^2 < (k*p+1/2)^2 as appropriate.
    More simply, check kp is nearest integer to kq sqrt2.
    """
    return nearest_sqrt_d(k*q,2) == k*p


def pell_defect_certificate(j: int, p: int, q: int, k: int) -> dict:
    n = k*q
    p2 = nearest_sqrt_d(n,2)
    y = nearest_sqrt_d(n,3)
    D2 = p2*p2 - 2*n*n
    D3 = y*y - 3*n*n
    nowrap = no_wrap(p,q,k)
    if nowrap:
        assert p2 == k*p
        assert D2 == k*k*((-1)**(j+1))
    # This certificate has no floating computations.
    # |D2 D3|/n is a rational bound corresponding to the Littlewood target.
    return dict(j=j,k=k,n=n,nowrap=nowrap,first_defect=D2,
                second_defect=D3,normalized_defect=Fraction(abs(D2*D3),n))


def distance_to_integer_of_fraction(t: Fraction) -> Fraction:
    numerator = t.numerator % t.denominator
    return Fraction(min(numerator, t.denominator-numerator), t.denominator)


def safe_open_interval(K: int, eps: Fraction):
    """An explicit interval around 1/(K+1) avoiding all weighted resonances.

    For 1<=k<=K, k^2 || k t || >= eps throughout this closed interval.
    Strict >eps for all t in the interval (including endpoints).
    """
    assert K>=1 and 0<eps<Fraction(1,K+1)
    center = Fraction(1,K+1)
    delta = (center-eps) / (2*K**3)
    for endpoint in (center-delta, center, center+delta):
        assert all(k*k*distance_to_integer_of_fraction(k*endpoint)>eps
                   for k in range(1,K+1))
    return center-delta,center+delta




def graph_scc_certificate(numerator: int, denominator: int, M: int=480) -> dict:
    """Finite OVER-APPROXIMATION of no-hit toral dynamics.

    Integer cells for x,y mod 1. Edges: (a,b)->(b,(a+2*b+t) mod M)
    for t in 0..3, deliberately including an extra t=3 transition.
    Branching SCCs of this graph are not necessarily actual survivor orbits.
    """
    safe=[a for a in range(M) if (a+1)*denominator>=numerator*M
          and a*denominator<=(denominator-numerator)*M]
    lo=safe[0]
    L=len(safe)
    adj=[[] for _ in range(L*L)]
    rev=[[] for _ in range(L*L)]
    for a in safe:
        for b in safe:
            v=(a-lo)*L+(b-lo)
            for t in set((0,1,2,3)):
                cc=(a+2*b+t)%M
                if lo<=cc<lo+L:
                    w=(b-lo)*L+(cc-lo)
                    adj[v].append(w)
                    rev[w].append(v)
    seen=bytearray(len(adj))
    order=[]
    for v in range(len(adj)):
        if seen[v]:continue
        seen[v]=1
        stack=[(v,0)]
        while stack:
            u,i=stack[-1]
            if i<len(adj[u]):
                w=adj[u][i]
                stack[-1]=(u,i+1)
                if not seen[w]:
                    seen[w]=1
                    stack.append((w,0))
            else:
                order.append(u)
                stack.pop()
    seen=bytearray(len(adj))
    cycles=[]
    for v in reversed(order):
        if seen[v]:continue
        seen[v]=1
        todo=[v]
        comp=[]
        while todo:
            u=todo.pop()
            comp.append(u)
            for w in rev[u]:
                if not seen[w]:
                    seen[w]=1
                    todo.append(w)
        if len(comp)>1 or any(u in adj[u] for u in comp):
            cycles.append(comp)
    branched=0
    for comp in cycles:
        S=set(comp)
        for v in comp:
            if sum(w in S for w in adj[v])>1:branched+=1
    return dict(grid=M,threshold=f'{numerator}/{denominator}',
                vertices=L*L,cyclic_scc_count=len(cycles),
                cyclic_scc_sizes=sorted(map(len,cycles)),
                branching_cells=branched)


def check_graph():
    a=graph_scc_certificate(3,14)
    b=graph_scc_certificate(1,5)
    assert a['cyclic_scc_sizes']==[1,3,4,12,18,24],a
    assert b['cyclic_scc_sizes']==[1380],b
    print('GRAPH OVER-APPROXIMATION (480 grid):',a)
    print('GRAPH OVER-APPROXIMATION (480 grid):',b)
    print('GRAPH CHECK: PASS. Cyclic graph paths are NOT automatically real orbits.')

def positive_tests():
    assert list(pell_pairs(5)) == [
        (0,1,1),(1,3,2),(2,7,5),(3,17,12),(4,41,29),(5,99,70)]
    for j,p,q in pell_pairs(100):
        assert p*p-2*q*q == (-1)**(j+1)
        assert nearest_sqrt_d(q,2)==p
        for k in (1,2,4,8):
            data = pell_defect_certificate(j,p,q,k)
            if data['nowrap']:
                assert data['first_defect'] == ((-1)**(j+1))*k*k
            # Irrationality and |m^2-3n^2|>=1 force
            # k^2||kq sqrt3|| > k/(4q), an exact algebraic theorem.
            # As integer implication, ||N sqrt3|| > 1/(4N) is equivalent
            # to excluding |N sqrt3 - nearest| <= 1/(4N).
            assert not sqrt3_distance_less(k*q,1,4*k*q)
    assert weighted_hit(12,1,1,4)  # ||12sqrt3|| < 1/4
    assert not weighted_hit(12,1,1,5)  # but not < 1/5
    assert no_wrap(17,12,1)
    assert not no_wrap(1,1,2)
    for K in (2,4,8,16):
        lo,hi=safe_open_interval(K,Fraction(1,10*(K+1)))
        assert lo<hi
    print('POSITIVE CONTROL: PASS (Pell norms, exact sqrt comparisons, no-wrap, resonance, open avoidance interval)')


def negative_control() -> int:
    # Intentionally false claim: k*p_j is *always* the nearest integer
    # to k*q_j sqrt2, without assuming k*eta_j<1/2.
    # Counterexample j=0, k=2: p=q=1, and nearest(2sqrt2)=3, not 2.
    actual = nearest_sqrt_d(2,2)
    false_prediction = 2
    assert actual == 3 and false_prediction == 2
    print('EXPECTED FAILURE: invalid no-wrap generalization at j=0,k=2: '
          f'nearest(2sqrt2)={actual}, but k*p_j={false_prediction}; '
          'the missing condition is k*|q_j sqrt2-p_j|<1/2.')
    return 2


def run(jmax:int,kmax:int,eps:Fraction):
    total=0
    hit=0
    hit_nontrivial=[]
    no_wrap_fail=0
    for j,p,q in pell_pairs(jmax):
        for k in range(1,kmax+1):
            total+=1
            good=weighted_hit(q,k,eps.numerator,eps.denominator)
            nowrap=no_wrap(p,q,k)
            if not nowrap: no_wrap_fail+=1
            if good:
                hit+=1
                if k>1 and len(hit_nontrivial)<6:
                    hit_nontrivial.append((j,k,q,k*q,nowrap))
    print(f'FINITE CERTIFICATE: j=0..{jmax}, k=1..{kmax}; '
          f'pairs={total}, weighted_hits={hit}, no_wrap_false={no_wrap_fail}, eps={eps}')
    print('EXAMPLE TWO-PARAMETER HITS (j,k,q_j,n,no-wrap):')
    for row in hit_nontrivial:print('  ',row)
    # Finiteness of the scan is explicitly not an asymptotic claim.


def main():
    a=argparse.ArgumentParser()
    a.add_argument('--negative-control', action='store_true')
    a.add_argument('--self-test', action='store_true')
    a.add_argument('--graph-check', action='store_true')
    a.add_argument('--jmax',type=int,default=100)
    a.add_argument('--kmax',type=int,default=32)
    a.add_argument('--eps-num',type=int,default=1)
    a.add_argument('--eps-den',type=int,default=10)
    args=a.parse_args()
    if args.negative_control:
        raise SystemExit(negative_control())
    if args.self_test: positive_tests()
    if args.graph_check: check_graph()
    if args.jmax<0 or args.kmax<1 or args.eps_num<0 or args.eps_den<1:
        a.error('nonnegative sizes and positive denominators required')
    run(args.jmax,args.kmax,Fraction(args.eps_num,args.eps_den))

if __name__=='__main__':main()
