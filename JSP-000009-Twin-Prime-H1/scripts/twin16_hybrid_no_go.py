#!/usr/bin/env python3
# coding: utf-8
"""38D mixed cap+epsilon simplex: rigorous necessary conditions.
Standard library only; expected runtime < 2 seconds.

  python twin16_hybrid_no_go.py --check      # exit 0
  python twin16_hybrid_no_go.py --negative   # EXPECTED exit 2

Analytic hypotheses NOT tested: MPZ and Type-I/II/III distribution covering
expanded sieve moduli, numerical value of full variational supremum.
"""
from fractions import Fraction as Q
import argparse
import sys

K = 38

def ln_bracket(n: int, N: int = 340):
    """Exact rationals A <= ln(n) <= B using 2*atanh((n-1)/(n+1))."""
    z=Q(n-1,n+1); z2=z*z; term=z; total=Q(0)
    for j in range(N):
        total+=2*term/Q(2*j+1)
        term*=z2
    tail=2*term/(Q(2*N+1)*(1-z2))
    return total,total+tail

def U_bracket(k=K):
    a,b=ln_bracket(k)
    return Q(k,k-1)*a,Q(k,k-1)*b

def check_case(name,omega,delta,eps):
    rho=Q(1,4)+omega
    alpha=delta/rho
    T=1/rho
    U_lo,U_hi=U_bracket()
    upper=min((1+eps)*U_hi,K*alpha)
    lower_bound_on_upper=min((1+eps)*U_lo,K*alpha)
    no_go=upper<=T
    print(f'{name:24s} ω={float(omega):.9g} δ={float(delta):.9g} '
          f'ε={float(eps):.9g} α={float(alpha):.9g} '
          f'T={float(T):.11g} M≤{float(upper):.11g} '
          + ('NO-GO' if no_go else 'NOT EXCLUDED'))
    assert lower_bound_on_upper<=upper
    if no_go: assert upper<=T
    return no_go

def check():
    lo,hi=U_bracket()
    expected=Q('3.735899299178450245')
    assert lo<expected<hi, 'failed U38 positive control'
    clo=1/hi-Q(1,4); chi=1/lo-Q(1,4)
    assert clo<Q('0.0176731678019016265')<chi
    print('POSITIVE CONTROL: U38 in rigorous rational enclosure')
    print(f'  U38 ≈ {float(lo):.16g}; omega_crit ≈ {float(clo):.16g}')
    print('Encoded constraints: k=38; 0≤ti≤α; Σti≤1+ε;')
    print('  Ji integrates over Σ_{j≠i}tj≤1−ε; α=δ/(1/4+ω);')
    print('  threshold T=1/(1/4+ω); M≤min((1+ε)U38,38α).')
    print('  No analytic mixed MPZ+BV inference is encoded.')
    print('CASES:')
    assert check_case('calibrate_eps_fail',Q('.016'),Q('.03'),Q('.006'))
    assert not check_case('calibrate_not_excluded',Q('.016'),Q('.03'),Q('.007'))
    assert check_case('delta_no_go_any_eps',Q('.0142'),Q('.02'),Q('.10'))
    assert not check_case('satisfies_two_necessary',Q('.0142'),Q('.0284'),Q('.05'))
    # Published 182 source: romyar1/prime-gaps-lean/formal/TrialData182.lean
    # First 'new' dense-divisible ladder row; trialRadius is the radial
    # enlargement in that project, NOT identical to (1+epsilon)R_38.
    eps182=Q(1379373467,1312494500)-1
    row0omega=Q(745751395251011,283498812000000000)
    row0delta=Q(745496910019,26249890000000)
    assert check_case('182-first-new-naive',row0omega,row0delta,eps182)
    assert check_case('182-last-new-naive',Q(71,5000),
                      Q(96799,32000000000),eps182)
    # Global no-go for delta <= 1/38 regardless of epsilon.
    for delta in [Q(0),Q(1,100),Q(1,38)]:
        rho=Q(1,4)+Q('.0142')
        assert K*(delta/rho)<=1/rho
    # For omega=0.016, epsilon=0.006 cannot pass even if delta is large.
    assert (1+Q('.006'))*hi<1/(Q(1,4)+Q('.016'))
    print('PASS: all proven comparisons used exact rationals + log brackets.')
    return 0

def negative():
    # Deliberately claim increasing epsilon repairs tiny delta.
    omega=Q('.0142'); delta=Q('.02'); eps=Q('.10')
    upper=min((1+eps)*U_bracket()[1],K*delta/(Q(1,4)+omega))
    T=1/(Q(1,4)+omega)
    if not upper>T:
        print('EXPECTED FAILURE: false "mixed quotient > MPZ threshold" rejected.')
        print('Exit code = 2 (required negative control).')
        return 2
    print('ERROR: incorrect claim unexpectedly accepted')
    return 1

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--negative',action='store_true')
    args=parser.parse_args()
    sys.exit(negative() if args.negative else check())
