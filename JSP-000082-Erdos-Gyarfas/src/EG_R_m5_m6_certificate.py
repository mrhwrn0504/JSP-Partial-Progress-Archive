#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Exact independent certificate for the three-reflection D_12 branch.

Hypotheses of the CONDITIONAL theorem:
 G=<a,b,c>, a,b,c distinct involutions; M normal abelian;
 G/M=D_12, with three distinct reflection images;
 theorem 27.1 (abelian index-two Cayley graphs) is available.

The program verifies the finite algebraic/combinatorial inputs.  The
implications from closed six-letter words to 4/8 cycles are established in
EG_R_m6_completion_report.md, not delegated to numerical graph searches.

Run:
 python EG_R_m6_completion_certificate.py
 python EG_R_m6_completion_certificate.py --negative mutate-word
 python EG_R_m6_completion_certificate.py --negative wrong-quotient
 python EG_R_m6_completion_certificate.py --negative broken-bridge
 python EG_R_m6_completion_certificate.py --negative nonabelian-kernel
The four negative tests intentionally alter real mathematical inputs and
exit with status 2 after the expected assertion fails.
"""
import argparse
from collections import defaultdict, deque
from itertools import combinations
from math import gcd

W16 = 'acabacbacacbcabc'
CLOSED_SIX = {
    'bacacb': 'ac-square',
    'bcacab': 'ac-square',
    'bacbac': 'K-abelian',
    'bcabca': 'K-abelian',
    'cabacb': 'b-commutes-ac',
    'acbcab': 'b-commutes-ac',
}
AP = {(1,2), (1,5), (4,5)}
NON_AP = {(1,3),(1,4),(2,3),(2,5),(3,4),(3,5)}


def qmul(m, x, y):
    return ((x[0] + (-1 if x[1] else 1)*y[0]) % m, x[1]^y[1])


def qprefixes(m, s, t, word, start=(0,0)):
    gen={'a':(0,1), 'b':(s,1), 'c':(t,1)}
    pos=start
    out=[pos]
    for letter in word:
        pos=qmul(m,pos,gen[letter]);out.append(pos)
    return out


def qcurrent(m,s,t,word):
    """Net signed traversals of labelled UNDIRECTED quotient edges.

    Every edge is represented as (rotation_vertex_index, letter).
    Direction rotation -> reflection is +1; reverse is -1.
    """
    off={'a':0,'b':s,'c':t}
    curr=defaultdict(int)
    pos=(0,0)
    trace=[]
    for c in word:
        k,e=pos
        if e==0:
            idx=k;sign=+1
        else:
            idx=(k-off[c])%m;sign=-1
        curr[(idx,c)]+=sign
        new=qmul(m,pos,(off[c],1))
        trace.append((pos,c,new,(idx,c),sign))
        pos=new
    return pos,{k:v for k,v in curr.items() if v},trace


def aff_equivalent(m, triples, target):
    return any({(u*x+v)%m for x in target}==set(triples)
               for u in range(1,m) if gcd(u,m)==1
               for v in range(m))


def verify_geometry():
    split={'AP':set(), 'nonAP':set()}
    for s in range(1,6):
        for t in range(s+1,6):
            if gcd(6,s,t)!=1:continue
            is_ap=aff_equivalent(6,{0,s,t},{0,1,2})
            is_np=aff_equivalent(6,{0,s,t},{0,1,3})
            assert is_ap != is_np,(s,t,is_ap,is_np)
            split['AP' if is_ap else 'nonAP'].add((s,t))
    assert split == {'AP':AP,'nonAP':NON_AP},split
    # Quotient base configuration for AP: two disjoint four-cycles,
    # connected by an internally disjoint 4-edge path.
    A=qprefixes(6,1,2,'abcb')
    P=qprefixes(6,1,2,'caba')
    B=qprefixes(6,1,2,'babc',start=P[-1])
    assert A[0]==A[-1] and B[0]==B[-1]
    assert len(set(A[:-1])) == len(set(B[:-1])) ==4
    assert len(set(P))==5 and P[0] in A and P[-1] in B
    assert set(A[:-1]).isdisjoint(B[:-1])
    assert set(P[1:-1]).isdisjoint(set(A[:-1])|set(B[:-1]))
    return split,A,P,B


def verify_W16():
    assert len(W16)==16
    assert all(W16[k]!=W16[(k+1)%16] for k in range(16))
    end,cur,trace=qcurrent(6,1,3,W16)
    assert end==(0,0) and not cur, ('universal 16 voltage failure',end,cur)
    # Enumerate all cyclic six-letter segments, rather than assuming
    # that a generic abstract diagram provides a complete case split.
    doubled=W16+W16
    closed={}
    for k in range(16):
        sub=doubled[k:k+6]
        if qprefixes(6,1,3,sub)[-1]==(0,0):
            closed[k]=sub
    assert len(closed)==6,closed
    assert set(closed.values())==set(CLOSED_SIX),(closed,CLOSED_SIX)
    # A directly checkable edge-use audit: 16 actual steps,
    # each used labelled edge has signed count exactly zero.
    edge_visits=defaultdict(list)
    for step,(_,_,_,edge,sign) in enumerate(trace):
        edge_visits[edge].append((step,sign))
    assert sum(len(xs) for xs in edge_visits.values())==16
    assert all(sum(sign for _,sign in xs)==0 for xs in edge_visits.values())
    return closed,trace,edge_visits


def smul(n,p,q):
    return tuple(p[q[i]] for i in range(n))


def sinv(n,p):
    x=[0]*n
    for i,j in enumerate(p):x[j]=i
    return tuple(x)


def finite_nonabelian_negative():
    # Nontrivial finite symmetric-group actions of the same three
    # formal involution letters.  The direct product with D12 is a
    # finite group with non-abelian normal kernel of the D12 projection.
    perm={
        'a':(0,1,4,5,2,3),
        'b':(3,5,4,0,2,1),
        'c':(5,4,3,2,1,0),
    }
    I=tuple(range(6))
    for g in perm.values():
        assert smul(6,g,g)==I
    def value(word):
        q=I
        for x in word:q=smul(6,q,perm[x])
        return q
    w=value(W16)
    assert w!=I, 'the universal W16 must FAIL without the abelian-kernel assumption'
    wa=smul(6,smul(6,perm['a'],w),perm['a'])
    # Both w and a w a have trivial D12 component; noncommutation
    # proves the kernel in the generated subgroup is nonabelian.
    assert smul(6,w,wa)!=smul(6,wa,w)
    # Enumerate the ACTUAL finite group generated by pairs
    # (dihedral reflection, permutation involution).
    gens={c:((k,1),perm[c]) for c,k in [('a',0),('b',1),('c',3)]}
    identity=((0,0),I)
    def gp_mul(x,y):
        return (qmul(6,x[0],y[0]),smul(6,x[1],y[1]))
    seen={identity};queue=deque([identity])
    while queue:
        e=queue.popleft()
        for g in gens.values():
            z=gp_mul(e,g)
            if z not in seen:seen.add(z);queue.append(z)
    assert len(seen)==720
    assert sum(q==(0,0) for q,p in seen)==60
    return w,wa


def real_semidirect(lambdas,p=7):
    """True finite (F_p^(2d)) rtimes D_12, R diagonals (lambda,lambda^-1)
    and T swaps coordinates in each two-dimensional block.
    """
    invs=[pow(lam,-1,p) for lam in lambdas]
    def act(k,e,v):
        out=[]
        for i,lam in enumerate(lambdas):
            u,w=v[2*i:2*i+2]
            if e:u,w=w,u
            out.extend((u*pow(lam,k,p)%p,w*pow(invs[i],k,p)%p))
        return tuple(out)
    def mul(x,y):
        v,k,e=x;w,l,f=y
        t=act(k,e,w)
        return (tuple((a+b)%p for a,b in zip(v,t)),
                (k+(-1 if e else 1)*l)%6,e^f)
    zero=(0,)*(2*len(lambdas))
    b=[];c=[]
    for lam in lambdas:
        b.extend(((-lam)%p,1))
        c.extend((1,(-pow(lam,3,p))%p))
    gen={'a':(zero,0,1), 'b':(tuple(b),1,1), 'c':(tuple(c),3,1)}
    ident=(zero,0,0)
    assert all(mul(g,g)==ident for g in gen.values())
    def path(word):
        u=ident;lst=[u]
        for x in word:
            u=mul(u,gen[x]);lst.append(u)
        return lst
    return mul,gen,ident,path


def verify_real_groups():
    examples=[]
    for eigenvalues in ((2,),(3,),(2,3)):
        mul,gen,ident,path=real_semidirect(eigenvalues)
        p16=path(W16)
        assert p16[-1]==ident
        p4=path('acac')
        if eigenvalues==(3,):
            assert p4[-1]==ident
        else:
            assert len(set(p16[:-1]))==16
        examples.append((eigenvalues,p4[-1]==ident,
                         len(set(p16[:-1]))==16))
    return examples



# ---------------------------------------------------------------------------
# NEW: m=5 universal 16-letter proof.  All six 3-reflection geometries
# are affine-equivalent to (0,1,2).  A closed 6-segment forces the
# even-word subgroup <ab,ac> to be CYCLIC (paper proof in report).
# ---------------------------------------------------------------------------
W16_M5='ababcacacabcbcac'
M5_REDUCTIONS={
    'ababca':'xxY',
    'bcacac':'Xyyy',
    'acacab':'yyx',
    'cabcbc':'YXyXy',
    'cbcaca':'YxYY',
    'cacaba':'YYX',
}

def schreier_even_word(word):
    parity=0;out=[]
    for ch in word:
        if ch in 'bc':
            z='x' if ch=='b' else 'y'
            out.append(z if parity else z.upper())
        parity^=1
    assert parity==0
    return ''.join(out)

def verify_m5():
    targets=[]
    for s in range(1,5):
        for t in range(s+1,5):
            assert gcd(5,s,t)==1
            assert aff_equivalent(5,{0,s,t},{0,1,2})
            targets.append((s,t))
    assert len(targets)==6
    w=W16_M5
    assert len(w)==16 and all(w[i]!=w[(i+1)%16] for i in range(16))
    q,c,trace=qcurrent(5,1,2,w)
    assert q==(0,0) and not c
    closed={}
    for i in range(16):
        sub=(w+w)[i:i+6]
        if qprefixes(5,1,2,sub)[-1]==(0,0):
            closed[i]=sub
    assert len(closed)==6 and set(closed.values())==set(M5_REDUCTIONS)
    assert {s:schreier_even_word(s) for s in closed.values()}==M5_REDUCTIONS
    # The five conjugacy classes of six-segment equations reduce to
    # x=y^3, x=y^-2, y=x^2. Their implications are formally proved
    # in the accompanying report, not inferred from sample primes.
    return closed,trace

def verify_m5_true_jordan():
    # p=5: real 2D non-semisimple D10-action with R^5=I.
    p=5;m=5
    R=((1,1),(0,1));T=((1,0),(0,p-1));I=((1,0),(0,1))
    def mm(A,B):
        return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%p
            for j in range(2)) for i in range(2))
    def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(2))%p
                for i in range(2))
    def power(A,n):
        Q=I
        for _ in range(n):Q=mm(Q,A)
        return Q
    assert power(R,5)==I and mm(mm(T,R),T)==power(R,4)
    gens={'a':((0,0),0,1),'b':((1,2),1,1),'c':((1,1),2,1)}
    identity=((0,0),0,0)
    def mul(x,y):
        v,k,e=x;w,l,f=y
        A=mm(power(R,k),T if e else I)
        z=mv(A,w)
        return (((v[0]+z[0])%p,(v[1]+z[1])%p), (k+(-1 if e else 1)*l)%m,e^f)
    assert all(mul(g,g)==identity for g in gens.values())
    x=identity;prefix=[]
    for c in W16_M5:
        prefix.append(x);x=mul(x,gens[c])
    assert x==identity and len(set(prefix))==16
    seen={identity};queue=deque([identity])
    while queue:
        x=queue.popleft()
        for g in gens.values():
            y=mul(x,g)
            if y not in seen:seen.add(y);queue.append(y)
    assert len(seen)==250
    return len(seen),len(prefix)


def negative(which):
    try:
        if which=='m5-mutate-word':
            w=W16_M5[:6]+'b'+W16_M5[7:]
            q,c,_=qcurrent(5,1,2,w)
            assert q==(0,0) and not c
        elif which=='mutate-word':
            w=W16[:8]+('a' if W16[8]!='a' else 'b')+W16[9:]
            q,c,_=qcurrent(6,1,3,w)
            assert q==(0,0) and not c
        elif which=='wrong-quotient':
            # Change reflection c's rotation index from 3 to 2:
            # the SAME 16-letter word ceases to be a zero-current word.
            q,c,_=qcurrent(6,1,2,W16)
            assert q==(0,0) and not c
        elif which=='broken-bridge':
            _,A,P,B=verify_geometry()
            # Actual perturbation of bridge: the first internal
            # vertex becomes a vertex on the first four-cycle.
            bad=P[:]
            bad[1]=A[1]
            assert set(bad[1:-1]).isdisjoint(set(A[:-1])|set(B[:-1]))
        elif which=='nonabelian-kernel':
            w,_=finite_nonabelian_negative()
            assert w==tuple(range(6))
        else:raise ValueError(which)
    except AssertionError:
        print('EXPECTED FAIL due to genuine mathematical input change:',which)
        return 2
    print('ERROR: corrupted mathematical input was unexpectedly accepted:',which)
    return 1


def main():
    par=argparse.ArgumentParser()
    par.add_argument('--negative',choices=(
        'mutate-word','wrong-quotient','broken-bridge','nonabelian-kernel','m5-mutate-word'))
    args=par.parse_args()
    if args.negative:return negative(args.negative)
    split,A,P,B=verify_geometry()
    six,trace,used=verify_W16()
    w,wa=finite_nonabelian_negative()
    examples=verify_real_groups()
    m5_six,m5_trace=verify_m5()
    m5_true=verify_m5_true_jordan()
    print('PASS all 9 generating reflection triples split exactly 3 AP / 6 non-AP')
    print('PASS AP: two disjoint 4-cycles plus 4-step internal-disjoint bridge')
    print('PASS non-AP W16: actual D12 edge use cancels on every labelled edge')
    print('W16:',W16)
    print('W16 labelled edge audit:',dict(sorted(used.items())))
    print('PASS all 6 and only 6 quotient-closed cyclic six-letter segments:')
    for start,word in sorted(six.items()):
        print(f'  start={start:2d} word={word} case={CLOSED_SIX[word]}')
    print('PASS finite nonabelian-kernel counterexample: W16 evaluates nontrivially')
    print('PASS true semidirect Cayley group checks:',examples)
    print('PASS m=5 six affine reflection geometries; W16 exact integer edge cancellation')
    print('PASS all six quotient-closed m=5 cyclic six-subwords with Schreier words:',m5_six)
    print('PASS true 250-element characteristic-5 Jordan group, simple 16-cycle:',m5_true)
    print('ALL m=5,6 R-CLASS CERTIFICATE INPUTS VERIFIED')
    print('THEOREM STATUS: conditional on accepted index-two abelian Theorem 27.1.')
    return 0

if __name__=='__main__':raise SystemExit(main())
