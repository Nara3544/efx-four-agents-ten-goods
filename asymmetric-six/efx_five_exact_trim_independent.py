#!/usr/bin/env python3
"""Independent physical-label verification of reserve extensions.
Usage: python3 efx_five_exact_trim_independent.py NONNEG_KERNEL POSITIVE_EXCEPTION_KERNEL
"""
import itertools
import runpy
import sys
from collections import defaultdict

SPECS=(((3,1,1),3),((3,2,0),3),((4,1,0),7),((5,0,0),15))
FAMILIES=('small','maximal','pair')

def states_all():
    S=defaultdict(set)
    # Assign physical goods (including each indistinguishable copy) separately.
    for owners in itertools.product(range(4),repeat=10):
        m=[0]*4
        for g,o in enumerate(owners):m[o]|=1<<g
        cut=m[-1];sizes=[q.bit_count() for q in m[:3]]
        f=tuple((q&31,(q>>5).bit_count())for q in m)
        if cut&992==992:
            if cut>992:S[0,'maximal'].add(f)
            if cut==992 and sorted(sizes)==[1,2,2]:S[0,'small'].add(f)
        for t in (3,7,15):
            if cut==t:S[0,'pair',t].add(f)
        if min(sizes)==0:continue
        for D in (1,2):
            n=5+D
            f=tuple((q&((1<<n)-1),(q>>n).bit_count())for q in m)
            if cut&992==992:
                if cut>992:S[D,'maximal'].add(f)
                if cut==992 and sorted(sizes)==[1,2,2]:S[D,'small'].add(f)
            if cut==3:S[D,'pair',3].add(f)
    return S

def canon(P,q):
    return tuple((sum(1<<g for g in T),r)for T,r in zip(P,q))

def constraints(U,exception):
    M=5+exception
    vectors=[tuple(int(m>>g&1)for g in range(M))+(r,)for m,r in U]
    for i in range(3):
        for j in range(4):
            if i==j:continue
            for kind,n in enumerate(vectors[j]):
                if n==0:continue
                row=[0]*(3*(M+1)+1)
                for h in range(M+1):
                    row[i*(M+1)+h]=vectors[i][h]-vectors[j][h]+(h==kind)
                yield ('q',False,tuple(row))

def expr(X):
    X=frozenset(X)
    if not X:return ('false',)
    if len(X)>1:return ('not',('and',X))
    q,s,coeff=next(iter(X))
    assert q=='q' and not s
    return ('q',True,tuple(-v for v in coeff))

def audit(K,S,exception,shape,mark):
    ZERO=0 if not exception else 1
    M=5+exception
    I=set()
    for j in range(3*(M+1)):
        d=[0]*(3*(M+1)+1);d[j]=1;d[-1]=-ZERO
        I.add(('q',False,tuple(d)))
    m=[((1<<n)-1)<<sum(shape[:j]) for j,n in enumerate(shape)]
    I.update(constraints(tuple((q,0)for q in m)+((((1<<exception)-1)<<5,5-exception),),exception))
    T={f:S[exception,f]for f in FAMILIES[:-1]}
    T['pair']=S[exception,'pair',mark]
    official=defaultdict(set)
    for f,P,q in K['all_partitions']():official[f].add(canon(P,q))
    assert T==official
    for U in set().union(*T.values()):
        X=tuple(constraints(U,exception))
        I.add(expr(X))
        if not exception: I.add(expr(t for t in X if any(t[2][:-1]) or t[2][-1]<0))
    B=K['base']()
    assert I==B,(len(I),len(B),len(I^B))
    print(exception,shape,mark,'all counts and assertions match:',{f:len(L)for f,L in T.items()},len(I),flush=True)

def run(x,y):
    S=states_all()
    for shape,mask in SPECS:
        sys.argv=[x,''.join(map(str,shape)),str(mask)]
        audit(runpy.run_path(x),S,0,shape,mask)
    for D in (1,2):
        sys.argv=[y,str(D)]
        audit(runpy.run_path(y),S,D,(3,1,1),3)

if __name__=='__main__':run(*sys.argv[1:])
