#!/usr/bin/env python3
"""Littlewood (sqrt2,sqrt3), Round 17: exact 3-subfield units and cubic control.

Only Python standard library. No scanning for Littlewood records.

Usage:
    python littlewood17_units_cert.py --self-test
    python littlewood17_units_cert.py --cubic-control
    python littlewood17_units_cert.py --negative-control

The intentionally false negative control prints EXPECTED FAILURE and exits code 2.
Decimal arithmetic uses PREC=180 significant decimal digits, and is
used ONLY for finite numerical control/verification. All quartic
coefficients, norms and polynomial traces are exact Python integers.
"""

import argparse
from decimal import Decimal, getcontext, ROUND_FLOOR
import sys

PREC = 180
getcontext().prec = PREC

# K=Q(sqrt2,sqrt3): coefficients of 1,sqrt2,sqrt3,sqrt6.
ONE4=(1,0,0,0)
UNIT2=(1,1,0,0)        # 1+sqrt2, norm in Q(sqrt2)=-1
UNIT3=(2,0,1,0)        # 2+sqrt3
UNIT6=(5,0,0,2)        # 5+2sqrt6


def kmul(a,b):
    A,B,C,D=a
    E,F,G,H=b
    return (
        A*E+2*B*F+3*C*G+6*D*H,
        A*F+B*E+3*(C*H+D*G),
        A*G+C*E+2*(B*H+D*F),
        A*H+D*E+B*G+C*F
    )


def power(base,n,mul,identity):
    assert n>=0
    out=identity
    while n:
        if n&1:out=mul(out,base)
        base=mul(base,base)
        n//=2
    return out


def kpower(base,n):return power(base,n,kmul,ONE4)


def norm4(a):
    A,B,C,D=a
    P=A*A+2*B*B-3*C*C-6*D*D
    Q=2*A*B-6*C*D
    return P*P-2*Q*Q


def construct(r,s,t):
    assert r>=2 and r%2==0 and s>=1 and t>=1
    U=kpower(UNIT2,r)
    V=kpower(UNIT3,s)
    W=kpower(UNIT6,t)
    coeff=kmul(kmul(U,V),W)
    m0,m2,m3,m6=coeff
    A,B=U[0],U[1]
    C,D=V[0],V[2]
    E,F=W[0],W[3]
    n=E*B*D+F*A*C
    x=E*A*D+2*F*B*C
    y=E*B*C+3*F*A*D
    assert (n,x,y)==(m6,m3,m2)
    assert A*A-2*B*B==1 and C*C-3*D*D==1 and E*E-6*F*F==1
    assert norm4(coeff)==1
    return (n,x,y,coeff,U,V,W)


# Cubic positive control: theta^3-3 theta+1=0, three distinct real roots.
# The units theta and (theta-1)^(-1) have polynomial descriptions.
ONE3=(1,0,0)
THETA=(0,1,0)
THETA_MINUS_ONE_INV=(-2,1,1)   # (theta-1)*(theta^2+theta-2)=1 mod f


def cmul(a,b):
    c=[0,0,0,0,0]
    for i in range(3):
        for j in range(3):c[i+j]+=a[i]*b[j]
    # theta^3=3 theta-1, theta^4=3theta^2-theta
    return (c[0]-c[3],c[1]+3*c[3]-c[4],c[2]+3*c[4])


def cpower(base,n):return power(base,n,cmul,ONE3)


def trace_cubic(a):
    a0,a1,a2=a
    return (3*a0+6*a2,
            6*a1-3*a2,
            6*a0-3*a1+18*a2)


def poly(x):return x*x*x-3*x+1


def bisect_root(lo,hi):
    lo,hi=Decimal(lo),Decimal(hi)
    fl=poly(lo)
    assert fl*poly(hi)<0
    for _ in range(750):
        mid=(lo+hi)/2
        fm=poly(mid)
        if fm==0:return mid
        if (fm>0)==(fl>0):
            lo,fl=mid,fm
        else:hi=mid
    return (lo+hi)/2


def cubic_control():
    r1=bisect_root('1.5','1.6')
    r2=bisect_root('0.3','0.4')
    r3=bisect_root('-1.9','-1.8')
    assert abs(poly(r1))<Decimal('1e-165')
    assert abs(poly(r2))<Decimal('1e-165')
    assert abs(poly(r3))<Decimal('1e-165')
    kappa=((abs(r3).ln()-abs(r2).ln()) /
           (abs(r3-1).ln()-abs(r2-1).ln()))
    assert Decimal('1.13')<kappa<Decimal('1.15')
    print('CUBIC CONTROL: f(theta)=theta^3-3theta+1;')
    print('rank-two units U_m = theta^m (theta-1)^(-round(kappa*m));')
    print('kappa =',str(kappa)[:45],'; Decimal precision =',PREC)
    vals=[]
    for m in range(5,51,5):
        k=int((kappa*m+Decimal('0.5')).to_integral_value(rounding=ROUND_FLOOR))
        element=cmul(cpower(THETA,m),cpower(THETA_MINUS_ONE_INV,k))
        q,p,z=trace_cubic(element)
        assert q>0
        E1=Decimal(q)*r1-Decimal(p)
        E2=Decimal(q)*r1*r1-Decimal(z)
        P=Decimal(q)*abs(E1)*abs(E2)
        # e_i -> 0; this is a finite calculation, not the analytic proof.
        assert P<Decimal('100')
        if m>=10:
            assert abs(E1)<Decimal('0.5') and abs(E2)<Decimal('0.5')
        print('  m=%2d k=%2d q_digits=%2d q|E1 E2|=%s' %
              (m,k,len(str(q)),str(P)[:33]))
        vals.append(P)
    print('POSITIVE CONTROL PASS: cubic unit traces have bounded product in tested cases')
    return max(vals)


def quartic_control():
    sqrt2=Decimal(2).sqrt()
    sqrt3=Decimal(3).sqrt()
    u=Decimal(1)+sqrt2
    v=Decimal(2)+sqrt3
    w=Decimal(5)+Decimal(2)*Decimal(6).sqrt()
    for r in (2,4,6,8):
        for s in (1,2,3):
            for t in (1,2,3):
                n,x,y,coef,U,V,W=construct(r,s,t)
                e2=Decimal(x)-sqrt2*Decimal(n)
                e3=Decimal(y)-sqrt3*Decimal(n)
                exact_e2=(u**(-r)/sqrt3)*(
                    ((v**s)*(w**(-t))-(v**(-s))*(w**t))/2)
                exact_e3=(v**(-s)/sqrt2)*(
                    ((u**r)*(w**(-t))-(u**(-r))*(w**t))/2)
                assert abs(e2-exact_e2)<Decimal('1e-135')
                assert abs(e3-exact_e3)<Decimal('1e-135')
                # The exact integer-coordinate factorization gives an independent check.
                A,B=U[0],U[1]
                C,D=V[0],V[2]
                E,F=W[0],W[3]
                assert n==E*B*D+F*A*C
                assert x==E*A*D+2*F*B*C
                assert y==E*B*C+3*F*A*D
    print('POSITIVE CONTROL PASS: 36 exact quartic unit/norm and sinh identities')
    # Show that the new n is not always B_r times an integer,
    # hence not simply the prior N=k*B_r parameterization.
    n,_,_,_,U,_,_=construct(4,2,1)
    assert U[1]==12 and n==478 and n%12!=0
    print('NON-Pell-multiple check: r=4,s=2,t=1 gives n=478, B_r=12, 12 does not divide 478')


def negative_control():
    n,x,y,coef,_,_,_=construct(2,1,1)
    actual=norm4(coef)
    wrong=(x*x-2*n*n)*(y*y-3*n*n)
    if actual==wrong:
        print('UNEXPECTED: false identity happened to hold',file=sys.stderr)
        raise SystemExit(1)
    print('EXPECTED FAILURE: false quartic norm identity N(beta) = '
          '(x^2-2n^2)(y^2-3n^2) rejected')
    print('  n=%d, x=%d, y=%d; N(beta)=%d, false rhs=%d' %
          (n,x,y,actual,wrong))
    raise SystemExit(2)


def main():
    pa=argparse.ArgumentParser()
    pa.add_argument('--self-test',action='store_true')
    pa.add_argument('--cubic-control',action='store_true')
    pa.add_argument('--negative-control',action='store_true')
    args=pa.parse_args()
    if args.negative_control:negative_control()
    if args.self_test or not args.cubic_control:
        quartic_control()
    if args.self_test or args.cubic_control:
        cubic_control()
    print('ALL REQUESTED POSITIVE CHECKS PASSED')

if __name__=='__main__':main()
