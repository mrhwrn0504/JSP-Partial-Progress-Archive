#!/usr/bin/env python3
"""Littlewood (sqrt2,sqrt3) round 13.

Exact arithmetic checks for Pell-index collision and strengthened gap lemma.
No finite check purports to prove an infinite Littlewood statement.

Claims checked:
  * p_j+q_j sqrt2=(1+sqrt2)^(j+1), p_j^2-2q_j^2=(-1)^(j+1).
  * for a pair j<j+h, M=|p_j q_{j+h}-p_{j+h} q_j|=q_{h-1}.
  * construct A,B integers from M*y_i = A*p_i+B*q_i;
    C=M sqrt3-B-A sqrt2 != 0 and
    Norm(C)=(B^2+2A^2-3M^2)^2-8*A^2*B^2 != 0.
  * old pair and variable-gap threshold, by exact integer inequalities.
  * NEW: if alpha in (1/2,1], two alpha-hits j<k must have
    k-j > c_alpha*j-4, with c_alpha=(alpha-1/2)*log(1+sqrt2)/log(3).
  * Negative control: an algebraic irrational in Q(sqrt2), namely sqrt2/2,
    has ||q_j alpha|| -> 1/2, so recurrence alone does not force near-zeros.
"""
import argparse
from math import isqrt
from fractions import Fraction


def pell(count):
    a, b = (1,1), (3,2)
    out=[]
    for j in range(count):
        p,q=a
        assert p*p-2*q*q == (-1)**(j+1)
        assert p%2 == 1
        out.append(a)
        a,b=b,(2*b[0]+a[0],2*b[1]+a[1])
    return out


def nearest_sqrt3(n):
    t=isqrt(3*n*n)
    # 4*3n² vs (2t+1)², always inequality strict for irrational
    return t + (4*3*n*n > (2*t+1)**2)


def small_rational_sqrt3(n,denom):
    """Exact ||n sqrt3|| < 1/denom (strict)."""
    y=nearest_sqrt3(n)
    z=3*n*n
    if z > y*y:
        return denom*denom*z < (denom*y+1)**2
    return denom*denom*z > (denom*y-1)**2


def ge_inv_sqrt3(n,C,Q):
    """Exact ||n sqrt3|| >= 1/(C sqrt(Q))."""
    y=nearest_sqrt3(n)
    D=C*C*Q
    lhs=D*(3*n*n+y*y)-1
    rhs=2*D*n*y
    return lhs>=0 and lhs*lhs >= 3*rhs*rhs


def multiply_K(x,y):
    """Integer multiplication in Z[sqrt2,sqrt3]."""
    a,b,c,d=x; A,B,C,D=y
    return (a*A+2*b*B+3*c*C+6*d*D,
            a*B+b*A+3*(c*D+d*C),
            a*C+c*A+2*(b*D+d*B),
            a*D+d*A+b*C+c*B)


def c_pair_data(pellseq,j,h):
    p0,q0=pellseq[j]
    p1,q1=pellseq[j+h]
    M=pellseq[h-1][1]
    d=p0*q1-p1*q0
    assert abs(d)==M
    y0,y1=nearest_sqrt3(q0),nearest_sqrt3(q1)
    A=M*(y0*q1-y1*q0)//d
    B=M*(p0*y1-p1*y0)//d
    assert M*y0==A*p0+B*q0
    assert M*y1==A*p1+B*q1
    norm=(B*B+2*A*A-3*M*M)**2-8*A*A*B*B
    assert norm!=0
    # Certified algebraic identity:
    # (p_j+q_j sqrt2) * (M sqrt3-B-A sqrt2)
    #   = (q_{j+h} sqrt3-y_{j+h})
    #     - (p_{h-1}-q_{h-1}sqrt2)*(q_j sqrt3-y_j)
    Cvec=(-B,-A,M,0)
    left=multiply_K((p0,q0,0,0),Cvec)
    ph,qh=pellseq[h-1]
    right_piece=multiply_K((ph,-qh,0,0),(-y0,0,q0,0))
    target=(-y1-right_piece[0],-right_piece[1],q1-right_piece[2],-right_piece[3])
    assert left==target, (j,h,'four-embedding identity failed')
    return A,B,M,norm


def is_alpha_hit(n,alpha):
    """Use exact integer comparison for alpha=3/4 or 1.
    Let e=|sqrt(3n²)-y|. e < n^(-3/4) iff e^4*n^3 < 1.
    This can be decided exactly using rational powers of sqrt(3).
    Rather than potentially fragile nested radical comparisons, use
    certified rational upper bound on e via Pell defect:
    e = |3 n²-y²|/(sqrt(3 n²)+y), and enclose sqrt via integer scaled floor.
    All 'hit' reports are conservative; ambiguous cases return None.
    """
    y=nearest_sqrt3(n)
    D=abs(3*n*n-y*y)
    # exact rational lower/upper bound with 10^30 scaling
    S=10**30
    floor_sqrt=isqrt(3*n*n*S*S)
    e_lo=Fraction(D*S, floor_sqrt+1+y*S)
    e_hi=Fraction(D*S, floor_sqrt+y*S)
    if alpha == Fraction(3,4):
        threshold4=Fraction(1,n**3)
        if e_hi**4 < threshold4: return True
        if e_lo**4 >= threshold4: return False
    elif alpha == Fraction(1):
        threshold=Fraction(1,n)
        if e_hi < threshold: return True
        if e_lo >= threshold: return False
    else:
        raise ValueError('only 3/4 or 1 supported for exact hit test')
    return None


def run(Jmax,hmax):
    last=max(3*Jmax+9, Jmax+hmax+1,2*hmax+9)
    vec=pell(last+1)
    q=[item[1] for item in vec]
    carry=0
    for j in range(last-1):
        if all(small_rational_sqrt3(q[i],4) for i in (j,j+1,j+2)):
            ys=[nearest_sqrt3(q[i]) for i in (j,j+1,j+2)]
            assert ys[2]==2*ys[1]+ys[0]
            carry+=1
    windows=0
    for J in range(Jmax+1):
        assert any(not small_rational_sqrt3(q[j],4) for j in range(J,3*J+9))
        windows+=1
    pair_checks=0
    gap_checks=0
    norm_checks=0
    for h in range(1,hmax+1):
        for j in range(0,Jmax+1):
            _,_,M,norm=c_pair_data(vec,j,h)
            norm_checks+=1
            if j>=2*h+6:
                C=8*3**h
                assert ge_inv_sqrt3(q[j],C,q[j]) or ge_inv_sqrt3(q[j+h],C,q[j]), (j,h)
                gap_checks+=1
            if h==1 and j>=4:
                assert ge_inv_sqrt3(q[j],10,q[j]) or ge_inv_sqrt3(q[j+1],10,q[j]), j
                pair_checks+=1
    # verify power-hit gap rule for alpha=3/4, with completely exact rational interval
    # decisions; a few round-off-boundary cases can be reported ambiguous (not used).
    alpha=Fraction(3,4)
    hits=[]
    uncertain=0
    for j in range(4,Jmax+1):
        result=is_alpha_hit(q[j],alpha)
        if result is None: uncertain+=1
        elif result: hits.append(j)
    assert uncertain==0, 'increase rational enclosure precision'
    # alpha=3/4 gives c_alpha=log(1+sqrt2)/(4log3)>1/5,
    # because (1+sqrt2)^5=41+29sqrt2>81=3^4.
    # Check the weaker but exact-integer consequence h>j/5-4.
    for ia,j in enumerate(hits):
        for k in hits[ia+1:]:
            assert 5*(k-j) > j-20
    large=[j for j in range(Jmax+1) if not small_rational_sqrt3(q[j],4)]
    expected_count=0
    if Jmax>=8:
        power=1
        while 27*power <= 2*Jmax+11:
            expected_count += 1
            power *= 3
    assert len(large)>=expected_count
    print(f'PASS: finite-window logarithmic count B({Jmax})={len(large)} >= {expected_count}')
    print(f'PASS: {windows} finite-window checks, {carry} no-carry recurrences')
    print(f'PASS: {norm_checks} exact nonzero biquadratic norm certificates')
    print(f'PASS: {pair_checks} adjacent + {gap_checks} variable-gap threshold checks')
    print(f'PASS: power-hit spacing tests (alpha=3/4), hits={len(hits)}, j<= {Jmax}')
    # Negative control: alpha=sqrt(2)/2, q_j*alpha is very close to odd p_j/2.
    # The resulting distance to integer tends to 1/2, not 0.
    # It is >1/4 as soon as |q_j sqrt2-p_j|<1/2, which holds for all j>=0.
    for j in range(Jmax+1):
        p,n=vec[j]
        # |q sqrt2-p|<1/2 exactly: sqrt(2n²) in (p-1/2,p+1/2)
        assert 8*n*n > (2*p-1)**2 and 8*n*n < (2*p+1)**2
    try:
        # Incorrect finite strengthening: ||q_8*(sqrt2/2)|| < 1/4.
        # We have already certified ||q_j*(sqrt2/2)|| >1/4 for each j.
        p,n=vec[8]
        assert not (p%2==1 and (2*p-1)**2 < 8*n*n < (2*p+1)**2), \
            'FALSE claim rejected at j=8: ||q_j*(sqrt2/2)|| < 1/4'
    except AssertionError as exc:
        print('EXPECTED NEGATIVE CONTROL FAILURE:', exc)
    # older local negative control is also enforced
    assert q[3]==12 and q[4]==29
    assert small_rational_sqrt3(12,4) and small_rational_sqrt3(29,4)
    print('EXPECTED FALSE 1/4-adjacent strengthening rejected at j=3,4')

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--Jmax',type=int,default=120)
    ap.add_argument('--hmax',type=int,default=12)
    args=ap.parse_args()
    if args.Jmax<4 or args.hmax<1: raise SystemExit('Jmax>=4,hmax>=1 required')
    run(args.Jmax,args.hmax)
