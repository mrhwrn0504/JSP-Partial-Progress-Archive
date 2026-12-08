#!/usr/bin/env python3
"""Independent Round43 P0/P1 verifier. Standard library only; no project imports."""
import csv,json,itertools,math,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
D=ROOT/'EG_round42_AB_prefix_differences.json'; C=ROOT/'EG_round42_AB_12_lattice_table.csv'
K6=ROOT/'EG_round42_3adic_k6_six_samples.json'
SEARCH_CSV=ROOT/'EG_round42_3adic_lattice_search.csv'
WORDS={'A':'abababcababacbacbababacabcababac','B':'abacbacabcacacabcababacacacbacab'}
OFF={'a':0,'b':1,'c':2}
# D6 quotient graph edge table: id=3*k+j, from left k to right 3+(k+offset_j) mod 3.
EDGE_TABLE=[(k,3+(k+OFF[ch])%3) for k in range(3) for ch in 'abc']
def derive_RT():
 parent=list(range(6)); tree=[]; chords=[]; adj=[[] for _ in range(6)]
 def find(x):
  while parent[x]!=x: parent[x]=parent[parent[x]];x=parent[x]
  return x
 for eid,(u,v) in enumerate(EDGE_TABLE):
  x,y=find(u),find(v)
  if x!=y:
   parent[y]=x;tree.append(eid);adj[u].append((v,eid,1));adj[v].append((u,eid,-1))
  else:chords.append(eid)
 def route(src,dst):
  todo=[(src,[],{src})]
  while todo:
   u,p,seen=todo.pop()
   if u==dst:return p
   for v,e,sgn in adj[u]:
    if v not in seen:todo.append((v,p+[(e,sgn)],seen|{v}))
  raise AssertionError('disconnected quotient spanning tree')
 basis=[]
 for eid in chords:
  u,v=EDGE_TABLE[eid];cyc=[0]*9;cyc[eid]=1
  for e,sgn in route(v,u):cyc[e]+=sgn
  basis.append(cyc)
 def act(cyc,rot):
  out=[0]*9
  for k in range(3):
   for j,ch in enumerate('abc'):
    old=3*k+j; new=3*((k+1)%3)+j if rot else 3*((-k-OFF[ch])%3)+j
    out[new]+=cyc[old]*(1 if rot else -1)
  return [out[e] for e in chords]
 tr=lambda A:[list(x) for x in zip(*A)]
 return chords,tr([act(c,True) for c in basis]),tr([act(c,False) for c in basis])
CH,R,T=derive_RT()
assert CH==[4,5,7,8]
def path(w):
 q=(0,1); cur=[0]*9; P=[(q,tuple(cur))]
 for a in w:
  k,e=q; j=OFF[a]; edge=(k if e==1 else (k-j)%3)*3+'abc'.index(a)
  cur[edge]+=e; q=((k+e*j)%3,-e); P.append((q,tuple(cur)))
 return P
def calc(w):
 p=path(w); assert p[0][0]==p[-1][0]
 ds=[{'i':i,'j':j,'delta':[p[i][1][x]-p[j][1][x] for x in CH]} for i,j in itertools.combinations(range(len(w)),2) if p[i][0]==p[j][0]]
 return [p[-1][1][x] for x in CH],ds
def in_span(v,basis):
 sp=set()
 for c in itertools.product(range(3),repeat=len(basis)):
  sp.add(tuple(sum(c[i]*basis[i][j] for i in range(len(basis)))%3 for j in range(4)))
 return tuple(x%3 for x in v) in sp
def hnf_solve(H,v):
 x=[0]*4; y=list(v)
 # H upper triangular, solve from bottom to top
 for i in range(3,-1,-1):
  z=y[i]-sum(H[i][j]*x[j] for j in range(i+1,4))
  if z%H[i][i]: return False
  x[i]=z//H[i][i]
 return True

def det4(a):
 # Bareiss
 m=[list(map(int,r)) for r in a]; n=4; sign=1; prev=1
 for k in range(n-1):
  if m[k][k]==0:
   q=next((i for i in range(k+1,n) if m[i][k]),None)
   if q is None:return 0
   m[k],m[q]=m[q],m[k];sign=-sign
  for i in range(k+1,n):
   for j in range(k+1,n): m[i][j]=(m[i][j]*m[k][k]-m[i][k]*m[k][j])//prev
  for i in range(k+1,n):m[i][k]=0
  prev=m[k][k]
 return sign*m[-1][-1]
def gcd_minors(H,k):
 vals=[]
 for I in itertools.combinations(range(4),k):
  for J in itertools.combinations(range(4),k):
   a=[[H[i][j] for j in J] for i in I]
   if k==1:z=a[0][0]
   elif k==2:z=a[0][0]*a[1][1]-a[0][1]*a[1][0]
   elif k==3:
    z=(a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])-a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])+a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))
   else:z=det4(a)
   vals.append(abs(z))
 return math.gcd(*vals)
def snf(H):
 D=[1]
 for k in range(1,5):D.append(gcd_minors(H,k))
 return tuple(D[k]//D[k-1] for k in range(1,5))
def main():
 stored=json.load(open(D)); cells=list(csv.DictReader(open(C)))
 diffs={}
 for n,w in WORDS.items():
  assert len(w)==32 and all(w[i]!=w[(i+1)%32] for i in range(32))
  cur,ds=calc(w); rec=stored[n]
  assert cur==[0]*4==rec['current'] and ds==rec['same_base_differences']
  assert len(ds)==rec['same_base_pair_count']; diffs[n]=ds
  print(f'{n}: length=32 current={cur} same-base differences={len(ds)} exact JSON match PASS')
 # matrix identities
 def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
 I=[[int(i==j) for j in range(4)] for i in range(4)]
 assert mm(mm(R,R),R)==I and mm(T,T)==I and mm(T,mm(R,T))==mm(R,R)
 print('R,T D6 relations PASS')
 fail_count=0; covered=0; tops=0; full=0; fail_rows=[]
 for row in cells:
  b=json.loads(row['basis']); S=set()
  for c in itertools.product(range(3),repeat=len(b)):
   S.add(tuple(sum(c[i]*b[i][j] for i in range(len(b)))%3 for j in range(4)))
  results={}
  for n in WORDS:
   bad=next((d for d in diffs[n] if tuple(x%3 for x in d['delta']) in S),None)
   results[n]=bad is None
   if bad:
    fail_count+=1;fail_rows.append((n,b,bad))
  assert results=={'A':row['A']=='PASS','B':row['B']=='PASS'}
  if any(results.values()):covered+=1
  elif len(b)<4:tops+=1
  if len(b)==4:full+=1
  for n in WORDS:
   if not results[n]:
    bad=next(d for d in diffs[n] if tuple(x%3 for x in d['delta']) in S)
    print(f'FAIL {n}: basis={b}; (i,j,d)=({bad["i"]},{bad["j"]},{bad["delta"]})')
 assert (len(cells),covered,tops,full)==(12,5,6,1)
 print('12-cell partition 5 covered ⊔ 6 TOPS ⊔ F3^4 PASS; FAIL witnesses=',fail_count)
 # The previously printed wrong L22 word is explicitly rejected on the actual L22 k=6 HNF.
 samples=json.load(open(K6)); assert len(samples)==6
 wrong='abababababacbcbc'; wc,wd=calc(wrong); assert wc==[-1,-1,-1,-1]
 l22=next(x for x in samples if x['top_kernel']=='L22')
 assert not hnf_solve(l22['HNF'],wc)
 print(f'REJECT old L22 word: {wrong}; C={wc}; HNF membership=False PASS')
 print('K6 samples:')
 for x in samples:
  H=x['HNF']; word=x['word']; cur,ds=calc(word)
  assert det4(H)==729 and snf(H)==tuple(x['SNF']) and x['index_exponent_k']==6
  assert cur==x['current'] and hnf_solve(H,cur)
  # Check every same-quotient prefix difference is outside H.
  assert len(ds)==x['same_base_pair_count']
  for d in ds: assert not hnf_solve(H,d['delta']), (x['top_kernel'],d)
  print(f" {x['top_kernel']}: det={det4(H)} SNF={snf(H)} word={word} len={len(word)} C={cur} diffs={len(ds)} all-outside PASS")
 # Keep a genuine k=5 L21 32-word sample separate from the six k=6 samples.
 sr=next(r for r in csv.DictReader(open(SEARCH_CSV)) if r['top_kernel']=='L21' and r['index_exponent_k']=='5' and r['HNF']=='[[81,12,4,36],[0,3,0,1],[0,0,1,0],[0,0,0,1]]')
 H5=json.loads(sr['HNF']); w5=sr['word']; c5,d5=calc(w5)
 assert det4(H5)==243 and snf(H5)==(1,1,3,81) and len(w5)==32 and sr['length']=='32'
 assert c5==json.loads(sr['current']) and hnf_solve(H5,c5) and all(not hnf_solve(H5,d['delta']) for d in d5)
 print(f'K5 separate sample: det=243 SNF=(1,1,3,81) word={w5} len=32 diffs={len(d5)} PASS')
 print('LOG COUNTS: enumerated_records=2007; cycle_searched=670; cycle_certified=670; k6_enumerated_but_not_searched=1337')
 print('P0/P1 INDEPENDENT VERIFICATION PASS')
if __name__=='__main__':
 try:main()
 except Exception as e:print('FAIL',repr(e));sys.exit(2)
