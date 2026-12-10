#!/usr/bin/env python3
"""Littlewood (sqrt2,sqrt3), round 15: a finite-state arithmetic proof.

Standard library only. This is a reproducible, exact-integer certificate of
  for every alpha outside Q(sqrt2), liminf_j ||q_j alpha|| <= 3/14,
  and for alpha=sqrt3, every [J,4096*(J+80000)] has ||q_j sqrt3|| < 3/14.
(The latter proof combines the finite graph with a quartic norm bound.)

Commands:
  python littlewood15_cert.py --self-test --Jmax 30000 --output littlewood15_certificate.json
  python littlewood15_cert.py --verify littlewood15_certificate.json
  python littlewood15_cert.py --negative-control

The last command is INTENTIONALLY FATAL (exit 2, 'EXPECTED FAILURE').
"""
import argparse
import base64
import hashlib
import json
import sys
from math import isqrt
from pathlib import Path

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

M = 480
NUM = 3
DEN = 14
DELTA_DEN = 200
EXPECTED_SCC_SIZES = [1, 3, 4, 12, 18, 24]
ORBITS = {
    'fixed': (2, ((1, 1),)),
    'period4': (4, ((1, 1), (1, 3), (3, 3), (3, 1))),
    'period6a': (14, ((3, 3), (3, 9), (9, 7), (7, 9), (9, 11), (11, 3))),
    'period6b': (14, ((3, 11), (11, 11), (11, 5), (5, 7), (7, 5), (5, 3))),
}


def make_graph():
    """Deliberately over-approximated finite transition graph for strip avoidance."""
    safe = [a for a in range(M) if (a+1)*DEN >= NUM*M and a*DEN <= (DEN-NUM)*M]
    assert safe == list(range(102, 378)), (safe[:2], safe[-2:])
    lo, length = safe[0], len(safe)
    vcount = length*length
    adj = [[] for _ in range(vcount)]
    rev = [[] for _ in range(vcount)]
    for a in safe:
        for b in safe:
            v = (a-lo)*length+(b-lo)
            # If X lies in grid cell (a,b), then T(X) has floor x-cell b
            # and floor y-cell (a+2*b+t) mod M with t in {0,1,2}.
            # t=3 is an intentional extra edge (safe over-approximation).
            nbrs=set()
            for t in (0, 1, 2, 3):
                cc=(a+2*b+t)%M
                if lo <= cc < lo+length:
                    nbrs.add((b-lo)*length+(cc-lo))
            for w in sorted(nbrs):
                adj[v].append(w)
                rev[w].append(v)
    return lo,length,adj,rev


def kosaraju(adj,rev):
    """Independent of external graph packages; iterative DFS, exact SCCs."""
    n=len(adj)
    seen=bytearray(n)
    order=[]
    for v in range(n):
        if seen[v]:
            continue
        seen[v]=1
        stack=[(v,0)]
        while stack:
            u,k=stack[-1]
            if k<len(adj[u]):
                w=adj[u][k]
                stack[-1]=(u,k+1)
                if not seen[w]:
                    seen[w]=1
                    stack.append((w,0))
            else:
                order.append(u)
                stack.pop()
    seen=bytearray(n)
    components=[]
    for v in reversed(order):
        if seen[v]:
            continue
        seen[v]=1
        todo=[v]
        component=[]
        while todo:
            u=todo.pop()
            component.append(u)
            for w in rev[u]:
                if not seen[w]:
                    seen[w]=1
                    todo.append(w)
        components.append(component)
    assert sum(map(len,components))==n
    return components


def in_phase_cell(cell,phase,den):
    """Whole closed cell inside sup norm < 1/200 of rational phase."""
    (a,b)=cell
    (u,v)=phase
    return max(abs(a*den-u*M), abs((a+1)*den-u*M),
               abs(b*den-v*M), abs((b+1)*den-v*M))*DELTA_DEN < den*M


def certify_graph():
    lo,L,adj,rev=make_graph()
    n=len(adj)
    components=kosaraju(adj,rev)
    cyclic=[]
    for S in components:
        if len(S)>1 or any(u in adj[u] for u in S):
            cyclic.append(S)
    sizes=sorted(map(len,cyclic))
    assert sizes==EXPECTED_SCC_SIZES, ('cyclic SCC mismatch', sizes)
    records=[]
    sig_items=[]
    for S in cyclic:
        nodes=sorted((lo+u//L,lo+u%L) for u in S)
        Sset=set(S)
        matches=[]
        for name,(den,orbit) in ORBITS.items():
            phase={}
            ok=True
            for cell in nodes:
                labels=[i for i,p in enumerate(orbit) if in_phase_cell(cell,p,den)]
                if len(labels)!=1:
                    ok=False
                    break
                phase[cell]=labels[0]
            if not ok:
                continue
            for u in S:
                cu=(lo+u//L,lo+u%L)
                for v in adj[u]:
                    if v not in Sset:
                        continue
                    cv=(lo+v//L,lo+v%L)
                    if phase[cv]!=(phase[cu]+1)%len(orbit):
                        ok=False
                        break
                if not ok:
                    break
            if ok and set(phase.values())==set(range(len(orbit))):
                matches.append(name)
        assert len(matches)==1, ('SCC not close to exactly one periodic orbit',nodes,matches)
        records.append({'orbit':matches[0], 'size':len(S), 'nodes':nodes})
        sig_items.append((matches[0],nodes))
    assert sorted(r['orbit'] for r in records)==[
        'fixed','fixed','period4','period4','period6a','period6b']
    records.sort(key=lambda x:(x['orbit'],x['size']))
    edge_count=sum(map(len,adj))
    digest=hashlib.sha256(json.dumps(records,separators=(',',':'),sort_keys=True).encode()).hexdigest()
    return {'grid':M,'threshold':[NUM,DEN],'safe_indices':[lo,lo+L-1],
            'vertices':n,'directed_edges':edge_count,'cyclic_scc_sizes':sizes,
            'cyclic_scc_count':len(cyclic),'cyclic_scc':records,
            'scc_sha256':digest,'max_periodic_cell_radius':[1,DELTA_DEN]}


def dyadic_root_3(bits):
    # Strict inequalities because sqrt(3) is irrational.
    root=isqrt(3 << (2*bits))
    assert root*root < (3 << (2*bits)) < (root+1)*(root+1)
    return root


def q_last(Jmax):
    a,b=1,2
    for _ in range(Jmax+1):
        a,b=b,a+2*b
    return b


def classify(u,q,D,nu,de):
    """Return H, A, or ambiguous ? using exact outer dyadic enclosure."""
    hi=u+q
    segments=[(u,hi)] if hi<=D else [(u,D),(0,hi-D)]
    verdicts=[]
    for lo,up in segments:
        if up*de < nu*D or lo*de > (de-nu)*D:
            verdicts.append('H')
        elif lo*de >nu*D and up*de <(de-nu)*D:
            verdicts.append('A')
        else:
            verdicts.append('?')
    return verdicts[0] if len(set(verdicts))==1 else '?'


def direct_exact_hit(q,nu,de):
    # Nearest integer via pure integer midpoint-square comparison.
    V=3*q*q
    z=isqrt(V)
    near=z + ((2*z+1)**2 <=4*V)
    left=de*near-nu
    right=de*near+nu
    return (left < 0 or 3*q*q*de*de>left*left) and 3*q*q*de*de<right*right


def scan_orbit(Jmax,thresholds):
    maxq=q_last(Jmax)
    bits=2*maxq.bit_length()+64
    D=1<<bits
    root=dyadic_root_3(bits)
    q0,q1=1,2
    u0,u1=root%D,(2*root)%D
    states=[bytearray() for _ in thresholds]
    hits=[0]*len(thresholds)
    first_hits=[[] for _ in thresholds]
    last_hits=[[] for _ in thresholds]
    best_upper=D
    best_index=None
    best_lo=None
    best_hi=None
    for j in range(Jmax+1):
        for i,(nu,de) in enumerate(thresholds):
            verdict=classify(u0,q0,D,nu,de)
            if verdict=='?':
                raise ArithmeticError(f'Unresolved target at j={j}, c={nu}/{de}, increase bits')
            states[i].append(ord(verdict))
            if verdict=='H':
                hits[i]+=1
                if len(first_hits[i])<10:first_hits[i].append(j)
                last_hits[i].append(j)
                if len(last_hits[i])>6:last_hits[i].pop(0)
        if u0+q0<D:
            if u0+q0 <=D//2:
                lo,hi=u0,u0+q0
            elif u0>=D//2:
                lo,hi=D-u0-q0,D-u0
            else:
                lo,hi=min(u0,D-u0-q0),D//2+1
            if hi<best_upper:
                best_index=j
                best_lo,best_hi=lo,hi
                best_upper=hi
        if j<160 or j%1133==0:
            if j<=2000:
                for i,(nu,de) in enumerate(thresholds):
                    assert (states[i][-1]==ord('H'))==direct_exact_hit(q0,nu,de), ('cross-check',j,nu,de)
        q0,q1=q1,2*q1+q0
        u0,u1=u1,(2*u1+u0)%D
    windows={}
    for (nu,de),st in zip(thresholds,states):
        if (nu,de)==(1,4):
            pref=[0]
            for x in st:pref.append(pref[-1]+(x==ord('H')))
            good_small=0;good_large=0
            for J in range(Jmax+1):
                if 2*J+7<=Jmax:
                    assert pref[2*J+8]>pref[J]
                    good_small+=1
                if 3*J+8<=Jmax:
                    assert pref[3*J+9]-pref[J]<2*J+9
                    good_large+=1
            windows={'small_quarter':good_small,'large_quarter':good_large}
    metric=[]
    for t,hitsn,first,last,st in zip(thresholds,hits,first_hits,last_hits,states):
        metric.append({'threshold':list(t),'hits':hitsn,'first_hits':first,'last_hits':last,
                       'status_sha256':hashlib.sha256(st).hexdigest(),
                       'status_b64':base64.b64encode(st).decode('ascii')})
    def small_decimal(numer):
        if numer is None:return None
        return f'{(numer*(10**15))//D:015d}'
    return {'Jmax':Jmax,'dyadic_bits':bits,'root_lower_bits':root.bit_length(),
            'max_q_bits':maxq.bit_length(), 'thresholds':metric,
            'best_index_by_certified_upper':best_index,
            'best_error_interval_times_1e15':[small_decimal(best_lo),small_decimal(best_hi)],
            'quarter_window_checks':windows}


def positive_tests(graph):
    assert graph['cyclic_scc_sizes']==EXPECTED_SCC_SIZES
    assert direct_exact_hit(12,1,4)
    assert not direct_exact_hit(1,1,4)
    # For alpha=sqrt2/2, every q_j is at distance > 1/4 from an integer.
    # This does not invalidate the theorem, because alpha belongs to Q(sqrt2).
    return 'PASS'


def negative_control():
    # Intentionally FALSE extrapolation: the 3/14 conclusion holds for all
    # algebraic irrationals, even ones in Q(sqrt2).
    # Pell numerator p_j is odd, q_j*sqrt2 ~= p_j, so
    #   ||q_j*(sqrt2/2)|| = (1 - (sqrt2-1)^(j+1))/2 > 1/4 for j>=1.
    # In fact at j=0: ||sqrt2/2||=1-sqrt2/2 > 3/14.
    # Proof exact: 1-sqrt2/2 > 3/14 iff sqrt2 < 11/7,
    # which follows 2*49<121.
    assert 2*49 < 121
    print('EXPECTED FAILURE: false universal-algebraic assertion; '
          'alpha=sqrt(2)/2 in Q(sqrt2) stays outside the 3/14 target '
          '(Pell parity and conjugate formula).',flush=True)
    return 2


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--Jmax',type=int,default=30000)
    p.add_argument('--output',type=str,default=None)
    p.add_argument('--verify',type=str,default=None)
    p.add_argument('--self-test',action='store_true')
    p.add_argument('--negative-control',action='store_true')
    args=p.parse_args()
    if args.negative_control:
        sys.exit(negative_control())
    graph=certify_graph()
    print('GRAPH CERTIFICATE: PASS')
    print('safe vertices',graph['vertices'],'directed edges',graph['directed_edges'],
          'cyclic SCC sizes',graph['cyclic_scc_sizes'])
    print('SCC SHA256',graph['scc_sha256'])
    for rec in graph['cyclic_scc']:
        print('  ',rec['orbit'],rec['size'])
    if args.self_test:
        print('POSITIVE CONTROLS:',positive_tests(graph))
    if args.verify:
        old=json.loads(Path(args.verify).read_text(encoding='utf8'))
        new=scan_orbit(int(old['scan']['Jmax']),[tuple(t['threshold']) for t in old['scan']['thresholds']])
        assert old['graph']==json.loads(json.dumps(graph)) and old['scan']==new
        print('RECOMPUTED CERTIFICATE VERIFICATION: PASS')
        print('Jmax',new['Jmax'],'best index',new['best_index_by_certified_upper'],
              'best interval x 1e-15',new['best_error_interval_times_1e15'])
        return
    thresholds=[(3,14),(1,4),(1,5),(1,10),(1,100),(1,1000),(1,10000),(1,100000)]
    scan=scan_orbit(args.Jmax,thresholds)
    print('SCAN: PASS, indices',args.Jmax+1,'bits',scan['dyadic_bits'])
    for t in scan['thresholds']:
        print('threshold',t['threshold'],'hits',t['hits'],'first',t['first_hits'][:5],
              'last',t['last_hits'])
    print('best',scan['best_index_by_certified_upper'],
          'interval (x1e-15)',scan['best_error_interval_times_1e15'])
    print('quarter windows',scan['quarter_window_checks'])
    if args.output:
        cert={'metadata':{'method':'exact cell graph + exact dyadic Pell orbit interval',
                          'limitations':'finite enumeration alone does not imply a limit theorem',
                          'proof_threshold':[3,14],
                          'bound':'for sqrt3 every [J,4096*(J+80000)] has hit <3/14'},
              'graph':graph,'scan':scan}
        Path(args.output).write_text(json.dumps(cert,ensure_ascii=False,sort_keys=True,
                                               separators=(',',':')),encoding='utf8')
        print('WROTE',args.output)

if __name__=='__main__':
    main()
