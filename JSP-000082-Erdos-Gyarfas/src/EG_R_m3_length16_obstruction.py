#!/usr/bin/env python3
"""Exhaust all cyclically reduced length-16 words over 3 involutions.
Count those with zero signed labelled-edge current on the D_6 quotient.
Standard library only; no search for cycles in large finite graphs.
"""
from collections import Counter

OFFSETS={'a':0,'b':1,'c':2}

def run():
    n=16; m=3; zero=(0,)*(3*m)
    counts=Counter()
    def visit(w,k,e,cur):
        if len(w)==n:
            if w[0]==w[-1]:return
            counts['cyclic_reduced']+=1
            if (k,e)!=(0,0):return
            counts['quotient_closed']+=1
            if cur==zero:counts['zero_integer_current']+=1
            return
        for c in 'abc':
            if w and w[-1]==c:continue
            shift=OFFSETS[c]
            i=k if e==0 else (k-shift)%m
            sign=1 if e==0 else -1
            a=list(cur);a[3*i+'abc'.index(c)]+=sign
            visit(w+c,(k+(-1 if e else 1)*shift)%m,e^1,tuple(a))
    visit('',0,0,zero)
    assert counts=={'cyclic_reduced':65538,
                    'quotient_closed':22188,
                    'zero_integer_current':0} or (
                        counts['cyclic_reduced']==65538 and
                        counts['quotient_closed']==22188 and
                        counts.get('zero_integer_current',0)==0)
    print('m=3 reduced words length16:',counts['cyclic_reduced'])
    print('D_6-closed words:',counts['quotient_closed'])
    print('zero integral current words:',counts.get('zero_integer_current',0))
    print('No universal zero-current cyclically reduced 16-word exists.')
if __name__=='__main__':run()
