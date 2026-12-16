
#!/usr/bin/env python3
"""Independent cone reconstruction. With --compare, run beside all three shipped kernels."""
from itertools import permutations,combinations
from fractions import Fraction as F
from collections import Counter
import pathlib,sys
V=range(4); G=range(10); P24=list(permutations(V)); MIDDLE=30; LOW=992
CORNERS=(((3,2,1),(4,3,1),(5,3,1)),((4,2,1),(5,3,1),(6,3,1)),((3,2,1),(4,2,1),(5,3,1)))
TESTS=(('middle',(2,2),61700,30430),('midlow',(2,0),58780,33430),('midup',(2,1),53180,30070))
def parts(mask,k):
    if k==1:yield (mask,);return
    b=mask&-mask;other=mask^b; sub=other
    while True:
        left=b|sub;right=mask^left
        if right.bit_count()>=k-1:
            for P in parts(right,k-1):yield (left,*P)
        if not sub:break
        sub=(sub-1)&other
SHAPES=((1,1,4,4),(1,2,3,4),(1,3,3,3),(2,2,2,4),(2,2,3,3))
P_all=tuple(parts(1023,4));require=len(P_all)==34105
assert require
P=tuple(b for b in P_all if tuple(sorted(s.bit_count() for s in b)) in SHAPES)
assert len(P)*24==634200
counts=[(int(bool(b&1)),(b&MIDDLE).bit_count(),(b&LOW).bit_count())for b in range(1024)]
def dot(c,b):return sum(a*x for a,x in zip(c,counts[b]))
def coeff(i,p,q,k=0):
    return ('q',False,tuple((int(bool((p>>g)&1))-int(bool((q>>g)&1))) if j==i else 0 for j in range(2) for g in G)+(-k,))
DOM={coeff(i,1<<g,0) for i in range(2) for g in G}
for arr in (range(1,5),range(5,10)):
    DOM.update(coeff(0,1<<g,1<<k) for g,k in combinations(arr,2))
assert len(DOM)==36
def partition_corners():
    # Half-space normals a*h+b*m+c >= 0 at ell=1.
    shared=[(0,1,-2),(0,-1,3)]
    low=shared+[(1,-1,-1),(1,-2,2),(-1,1,2),(-1,2,-1)]
    up=shared+[(1,-1,-2),(-1,2,0)]
    for i,A in enumerate((low,up)):
        R=set()
        for (a,b,c),(d,e,f) in combinations(A,2):
            det=a*e-b*d
            if not det:continue
            h,m=F(b*f-c*e,det),F(c*d-a*f,det)
            if all(a*h+b*m+c>=0 for a,b,c in A):R.add((h,m,F(1)))
        assert R==set(CORNERS[i]),(i,R)
        assert all(1<=m<=h for h,m,l in R)
    # Two affine endpoints split interval at the gap between their common bounds.
    for m in (F(2),F(5,2),F(3)):
        lower=max(m+1,2*m-2); bridge=min(m+2,2*m-1)
        assert bridge==2*m-1
        assert lower<=bridge<=2*m
    print('Exact half-space intersection vertices PASS',flush=True)
def classify(name,cats,want,clauses_want):
    n=0;orient=0; shares=Counter();sig=set();clauses=set()
    all_cost=[[ [dot(c,g) for g in range(1024)] for c in CORNERS[i]] for i in cats]
    all_trim=[[[u-min((c[0 if g==0 else 1 if g<=4 else 2] for g in G if B>>g&1),default=0)
                for B,u in enumerate(row)] for c,row in zip(CORNERS[cats[i]],all_cost[i])] for i in range(2)]
    for p in P:
        req=[[max(row[B] for B in p) for row in rows] for rows in all_trim]
        possible=[[j for j in V if all(row[p[j]]>=lim for row,lim in zip(all_cost[i],req[i]))] for i in range(2)]
        if not all(possible):continue
        for j in possible[0]:
            for k in possible[1]:
                if j==k:continue
                t0=[a for a in V if a not in (j,k)]
                for a,b in (t0,t0[::-1]):
                    X=(p[j],p[k],p[a],p[b])
                    n+=1
                    shape=tuple(sorted(s.bit_count() for s in X))
                    shares[shape]+=1
                    sig.add(tuple(counts[B] for B in X))
                    if cats[0]==cats[1] and X[0]>X[1]:continue
                    orient+=1
                    C=frozenset(coeff(i-2,B^(1<<g),X[i],1)
                                for i in (2,3) for a,B in enumerate(X)
                                if a!=i and B.bit_count()>=2 for g in G if B>>g&1)
                    clauses.add(('or',C))
    for Q in sig:
        for i,j in permutations(V,2):
            if i>=2:continue
            for h,m,l in CORNERS[cats[i]]:
                t=(h,m,l)
                for d,n_d in enumerate(Q[j]):
                    if not n_d:continue
                    assert sum(t[k]*(Q[i][k]-(Q[j][k]-int(k==d))) for k in range(3))>=0,(name,Q,i,j,t,d)
    assert n==want and len(clauses)==clauses_want,(name,n,len(clauses))
    assert orient==n//2 if cats[0]==cats[1] else orient==n
    print(name,n,orient,len(clauses),'signature count',len(sig),'by shape',dict(sorted(shares.items())),flush=True)
    return DOM|clauses
import os,ctypes as ct,time
if len(sys.argv)==1:
 for t in TESTS:classify(*t)
else:
 test=next(t for t in TESTS if t[0]==sys.argv[1]); S=classify(*test)-DOM
 # Raw exact SMT, either canonical unit-gap or experimentally stricter normalized.
 L=['(set-logic QF_LRA)']
 for i in range(2):
  for g in G:L.extend([f'(declare-const x{i}{g} Real)',f'(assert (>= x{i}{g} 0))'])
 for tier in (range(1,5),range(5,10)):
  for g,h in combinations(tier,2):L.append(f'(assert (>= x0{g} x0{h}))')
 def plus(a):
  return '0' if not a else a[0] if len(a)==1 else '(+ '+' '.join(a)+')'
 for _,C in sorted(S,key=lambda c:(len(c[1]),tuple(sorted(c[1])))):
  F=[]
  for _,_,k in sorted(C):
   a=plus([f'x{g//10}{g%10}'for g in range(20) if k[g]==1])
   b=plus([f'x{g//10}{g%10}'for g in range(20) if k[g]==-1]+['1'])
   F.append(f'(>= {a} {b})')
  L.append('(assert (or '+' '.join(F)+'))')
 L.append('(check-sat)')
 z=ct.CDLL('libz3.so.4');p,s=ct.c_void_p,ct.c_char_p
 def f(n,r,*a):
  x=getattr(z,'Z3_'+n);x.restype=r;x.argtypes=a;return x
 cfg=f('mk_config',p)()
 f('set_param_value',None,p,s,s)(cfg,b'timeout',os.environ.get('TIMEOUT','300000').encode())
 ctx=f('mk_context',p,p)(cfg)
 t0=time.monotonic()
 run=f('eval_smtlib2_string',s,p,s)
 ans=run(ctx,'\n'.join(L).encode());print(test[0],'result',ans.strip(),time.monotonic()-t0,flush=True)
 if ans.strip()==b'sat':print(run(ctx,b'(get-model)').decode(),flush=True)
