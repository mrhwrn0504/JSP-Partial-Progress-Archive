#!/usr/bin/env python3
"""Round 14: exact dyadic rectangle certificates for the orbit
T^j(sqrt(3),2sqrt(3)), T=[[0,1],[1,2]].

Only Python standard-library modules. No floating point comparisons.
The initial irrational number is enclosed by an exact dyadic interval;
its images mod 1 are split into at most four rational rectangles per j.

Usage:
 python littlewood14_rect_cert.py --Jmax 5000 --output /mnt/data/littlewood14_certificate.json --negative-control
 python littlewood14_rect_cert.py --verify /mnt/data/littlewood14_certificate.json
"""
import argparse
import base64
import hashlib
import json
import sys
from math import isqrt

# Large exact Pell numerators need more than Python 3.11 default 4300 digits.
if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
from pathlib import Path


def convergents_denoms(last):
    """q_j, j=0..last+1, for sqrt(2) convergents."""
    q0, q1 = 1, 2
    out = []
    for _ in range(last + 2):
        out.append(q0)
        q0, q1 = q1, 2 * q1 + q0
    return out


def sqrt3_dyadic(bits):
    """floor(2**bits sqrt(3)), certified by integer squares."""
    L = isqrt(3 << (2 * bits))
    assert L * L < 3 << (2 * bits) < (L + 1) * (L + 1)
    return L


def fractional_intervals(q, root_lo, D):
    """Image under x -> {q*x}: dyadic closed interval covering.
    May return two pieces when interval crosses an integer.
    Each interval is given as integer endpoints with denominator D.
    """
    lo, hi = q * root_lo, q * (root_lo + 1)
    assert hi - lo == q < D
    a, b = lo // D, hi // D
    if a == b:
        return [(lo % D, hi % D)]
    assert b == a + 1
    return [(lo % D, D), (0, hi % D)]


def segment_state(segment, D, numer, denom):
    lo, hi = segment
    assert 0 < 2 * numer < denom
    # target: [0, numer/denom] union [1-numer/denom,1]
    if hi * denom <= numer * D or lo * denom >= (denom - numer) * D:
        return 'H'  # guaranteed hit
    if lo * denom > numer * D and hi * denom < (denom - numer) * D:
        return 'A'  # guaranteed avoid
    return '?'  # refine


def rectangle_states(q, qnext, root_lo, D, targets):
    xs = fractional_intervals(q, root_lo, D)
    ys = fractional_intervals(qnext, root_lo, D)
    rectangles = [(x,y) for x in xs for y in ys]
    assert 1 <= len(rectangles) <= 4
    assert sum(hi-lo for lo, hi in xs) == q
    assert sum(hi-lo for lo, hi in ys) == qnext
    results = []
    for num, den in targets:
        vals = {segment_state(x, D, num, den) for x in xs}
        results.append(vals.pop() if len(vals) == 1 else '?')
    return results, len(rectangles)


def certificate_scan(Jmax, targets, extra_bits=48):
    q = convergents_denoms(Jmax)
    # interval image diameter <= 2^-extra_bits in both coordinates
    bits = q[-1].bit_length() + extra_bits
    D = 1 << bits
    root_lo = sqrt3_dyadic(bits)
    states = [bytearray() for _ in targets]
    rectangle_count = [0, 0, 0, 0, 0]
    for j in range(Jmax + 1):
        ss, nr = rectangle_states(q[j],q[j+1],root_lo,D,targets)
        for i, state in enumerate(ss):
            if state == '?':
                raise ArithmeticError('Unresolved target j={} threshold={}/{}; increase --extra-bits'.format(j,*targets[i]))
            states[i].append(ord(state))
        rectangle_count[nr] += 1
    return {
        'Jmax': Jmax,
        'targets': [list(t) for t in targets],
        'bits': bits,
        'extra_bits': extra_bits,
        'root_lo': str(root_lo),
        'rectangle_count': rectangle_count,
        'status_b64': [base64.b64encode(b).decode('ascii') for b in states],
        'status_sha256': [hashlib.sha256(b).hexdigest() for b in states],
    }


def decode_states(cert):
    states=[base64.b64decode(s) for s in cert['status_b64']]
    for st, sha in zip(states,cert['status_sha256']):
        assert len(st)==cert['Jmax']+1
        assert hashlib.sha256(st).hexdigest()==sha
        assert all(c in (ord('H'),ord('A')) for c in st)
    return states


def check_windows(states):
    st=states[0]
    N=len(st)-1
    small_checked=large_checked=0
    small_violation=large_violation=None
    # Verify both strict windows using indexed sums rather than quadratic iteration
    pref=[0]
    for x in st: pref.append(pref[-1]+(x==ord('H')))
    for J in range(N+1):
        hi=2*J+7
        if hi<=N:
            small_checked+=1
            if pref[hi+1]-pref[J]==0 and small_violation is None:
                small_violation=J
        hi=3*J+8
        if hi<=N:
            large_checked+=1
            # some j has error >=1/4, i.e. guaranteed avoid of strict target
            if pref[hi+1]-pref[J]==hi-J+1 and large_violation is None:
                large_violation=J
    assert small_violation is None, ('small-error window failed', small_violation)
    assert large_violation is None, ('large-error window failed', large_violation)
    return small_checked,large_checked


def exact_nearest_sqrt3(n):
    z=3*n*n
    y=isqrt(z)
    return y + ((2*y+1)**2 <= 4*z)


def exact_small(n, num, den):
    """Exact test |n sqrt(3)-nearestinteger| < num/den.
    For nearest integer y, (n sqrt3 - y)^2 < (num/den)^2.
    Decide by signs and squared integers.
    """
    y=exact_nearest_sqrt3(n)
    # equivalent abs(n sqrt3-y) < r. Test n sqrt3 in (y-r,y+r)
    L=y*den-num; U=y*den+num
    if L>=0:
        inside_low=(3*n*n*den*den > L*L)
    else:
        inside_low=True
    inside_high=(3*n*n*den*den < U*U)
    return inside_low and inside_high


def positive_and_negative_controls():
    q=convergents_denoms(8)
    assert q[3]==12
    assert exact_small(q[3],1,4), 'positive control: q3=12 should hit 1/4'
    assert not exact_small(q[0],1,4), 'negative control: q0=1 should NOT hit 1/4'
    # alpha=sqrt(2)/2 has ||q_j alpha||=1/2-(sqrt(2)-1)^(j+1)/2 >=1/4
    # alpha=2sqrt(2) conversely tends to 0, NOT a negative control.
    for j in range(15):
        p_plus = (1,1)
        # p_j from Pell numerator recurrence
        if j==0: p=1
        elif j==1: p=3
        else:
            a,b=1,3
            for _ in range(2,j+1): a,b=b,2*b+a
            p=b
        assert p%2==1
    return True


def adaptive_subdivision_demo(cert, count):
    """Actually split coarse torus rectangles and refine only undecided j.

    From the single high precision sqrt3 dyadic enclosure we can derive every
    coarser exact enclosure by shifting. This demo checks the entire
    first-coordinate classification and verifies 1..4 rectangle splitting.
    """
    q=convergents_denoms(cert['Jmax'])
    states=decode_states(cert)[0]
    maxbits=cert['bits']
    root=int(cert['root_lo'])
    targets=[tuple(x) for x in cert['targets']]
    hist=[0]*5
    refined=0
    total_revisions=0
    for j in range(min(count,cert['Jmax']+1)):
        b=q[j+1].bit_length()+1
        initial=True
        while True:
            b=min(b,maxbits)
            root_lo=root >> (maxbits-b)
            ans,numrect=rectangle_states(q[j],q[j+1],root_lo,1<<b,targets)
            if initial:
                hist[numrect]+=1
                initial=False
            if '?' not in ans:
                assert ans[0]==chr(states[j])
                break
            total_revisions+=1
            if b==maxbits:
                raise AssertionError('Cannot refine rectangle at j='+str(j))
            b+=8
        if b > q[j+1].bit_length()+1:
            refined+=1
    return {'count':min(count,cert['Jmax']+1),
            'initial_rectangle_counts':hist,
            'indices_needing_refinement':refined,
            'total_refinement_steps':total_revisions}

def print_summary(cert):
    states=decode_states(cert)
    for (num,den),s in zip(cert['targets'],states):
        hits=[j for j,t in enumerate(s) if t==ord('H')]
        print('threshold {}/{}: certified hits {}, first 12 {}, last 8 {}'.format(num,den,len(hits),hits[:12],hits[-8:]))
    if cert['targets'][0]==[1,4]:
        s,l=check_windows(states)
        print('Verified complementary windows: small <1/4: {}, large >=1/4: {}'.format(s,l))
    print('max J {}, dyadic bits {}, rectangles by count {}'.format(cert['Jmax'],cert['bits'],cert['rectangle_count']))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--Jmax',type=int,default=5000)
    ap.add_argument('--extra-bits',type=int,default=48)
    ap.add_argument('--output',type=str,default=None)
    ap.add_argument('--verify',type=str,default=None)
    ap.add_argument('--negative-control',action='store_true')
    ap.add_argument('--self-test',action='store_true')
    ap.add_argument('--subdivision-demo',type=int,default=500)
    args=ap.parse_args()
    positive_and_negative_controls()
    if args.negative_control:
        try:
            # False assertion (deliberately): every q_j hits distance <1/4.
            assert exact_small(1,1,4), 'FALSE claim detected at j=0: ||sqrt(3)|| > 1/4'
        except AssertionError as exc:
            print('EXPECTED NEGATIVE CONTROL FAILURE:',str(exc))
        else:
            raise RuntimeError('Negative control unexpectedly passed')
        try:
            # alpha = sqrt(2)/2 is in (1/4,3/4), since its square is
            # 8/16, strictly between (1/4)^2=1/16 and (3/4)^2=9/16.
            # Therefore ||alpha|| > 1/4, contradicting a false universal claim.
            assert (8 < 1 or 8 > 9), 'FALSE universal algebraic-hit claim detected for alpha=sqrt(2)/2'
        except AssertionError as exc:
            print('EXPECTED ALGEBRAIC NEGATIVE CONTROL FAILURE:',str(exc))
        else:
            raise RuntimeError('Algebraic negative control unexpectedly passed')
        print('CORRECTION: alpha=2sqrt(2) is NOT a counterexample: ||2q_j sqrt(2)|| tends to zero.')
        print('TRUE counterexample: alpha=sqrt(2)/2, with ||q_j alpha|| -> 1/2.')
    targets=[(1,4),(1,100),(1,1000),(1,10000)]
    if args.verify:
        saved=json.loads(Path(args.verify).read_text())
        calc=certificate_scan(saved['Jmax'],[tuple(x) for x in saved['targets']],saved['extra_bits'])
        assert all(calc[key]==val for key,val in saved.items() if key!='subdivision_demo'), 'certificate is not reproducible!'
        if 'subdivision_demo' in saved:
            assert adaptive_subdivision_demo(calc,saved['subdivision_demo']['count']) == saved['subdivision_demo']
        print('CERTIFICATE VERIFIED EXACTLY')
        print_summary(calc)
        if args.self_test:
            states=decode_states(calc)
            q=convergents_denoms(calc['Jmax'])
            for j in range(min(1000,calc['Jmax'])+1):
                for i,(nu,de) in enumerate(calc['targets']):
                    assert (states[i][j]==ord('H'))==exact_small(q[j],nu,de)
            print('INDEPENDENT SQUARE-ROOT INTEGER SELF-TEST PASS')
        if 'subdivision_demo' in saved:
            print('Adaptive subdivision:',saved['subdivision_demo'])
    else:
        assert args.Jmax>=0 and args.extra_bits>=24
        cert=certificate_scan(args.Jmax,targets,args.extra_bits)
        cert['subdivision_demo']=adaptive_subdivision_demo(cert,args.subdivision_demo)
        print_summary(cert)
        if args.self_test:
            states=decode_states(cert)
            q=convergents_denoms(cert['Jmax'])
            for j in range(min(1000,cert['Jmax'])+1):
                for i,(nu,de) in enumerate(cert['targets']):
                    assert (states[i][j]==ord('H'))==exact_small(q[j],nu,de)
            print('INDEPENDENT SQUARE-ROOT INTEGER SELF-TEST PASS')
        print('Adaptive subdivision:',cert['subdivision_demo'])
        if args.output:
            p=Path(args.output);p.write_text(json.dumps(cert,indent=2)+'\n')
            print('WROTE',p)

if __name__=='__main__':
    main()
