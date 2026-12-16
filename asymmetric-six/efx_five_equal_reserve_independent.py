#!/usr/bin/env python3
"""Third encoding: full physical-labelled allocations, then quotient reserve labels.
Usage: python3 efx_five_equal_reserve_independent.py path/to/kernel.py
"""
from collections import defaultdict
from itertools import product
from runpy import run_path
from sys import argv
RES=(1<<10)-32
CMP=31

def generate():
    states=defaultdict(set)
    # Every ten-good physical assignment, permitting empties until the
    # analytical positivity rule proves they are irrelevant to this lemma.
    for own in product(range(4),repeat=10):
        wc=own.count(3)
        a,b,c=map(own.count,(0,1,2))
        if min(a,b,c)==0:continue
        m=[0]*4
        for g,owner in enumerate(own):m[owner]|=1<<g
        cut=m[3]
        if cut==RES and sorted((a,b,c))==[1,2,2]:
            family='small'
        elif cut&RES==RES and cut!=RES:
            assert wc in (6,7)
            family='maximal'
        else:
            family=None
        state=tuple((q&CMP,(q&RES).bit_count()) for q in m)
        if family is not None:states[family].add(state)
        if cut&3==3:states['pair'].add(state)
    assert {f:len(S)for f,S in states.items()}=={'small':90,'maximal':240,'pair':2026}
    return states

def inequalities(U):
    B,C=zip(*U)
    columns=[tuple(int(b>>j&1)for j in range(5))+(c,)for b,c in U]
    for i in range(3):
        for j in range(4):
            if i==j:continue
            for g in range(6):
                if columns[j][g]==0:continue
                z=[0]*19
                for h in range(6):z[6*i+h]=columns[i][h]-columns[j][h]+(h==g)
                yield tuple(z)
def normalize(S):
    S=frozenset(S)
    return ('not',('and',S))
def canon(P):
    return tuple((sum(1<<g for g in S), c)for S,c in P)

def compare(kernel):
    S=generate()
    K=run_path(kernel)
    R=defaultdict(set)
    for kind,P,q in K['all_partitions']():R[kind].add(canon(zip(P,q)))
    assert S==R
    layout=((7,0),(8,0),(16,0),(0,5))
    E=set()
    for k in range(18):
        z=[0]*19
        z[k]=1;z[-1]=-1
        E.add(('q',False,tuple(z)))
    E|={('q',False,z)for z in inequalities(layout)}
    for U in set().union(*S.values()):
        E.add(normalize(('q',False,z)for z in inequalities(U)))
    C=K['base']()
    assert E==C,(len(E),len(C),len(E^C))
    print('Independent exact match:',{f:len(A)for f,A in S.items()},len(E))

if __name__=='__main__':compare(argv[1])
