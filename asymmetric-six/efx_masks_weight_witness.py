#!/usr/bin/env python3
"""Check graph coverage and two three-vertex obstruction families using integers."""
from itertools import permutations, product, combinations

V=range(4)
ARCS=tuple(permutations(V,2))
TEMPLATES=('01,02,03','01,02,03,12','01,02,03,12,13',
           '01,02,03,13,23','01,02,03,12,13,23')
VERTICES={
    '01,02,12': [
        [[4,4,4,8,8,12],[14,9,5,4,14,14],[14,9,4,5,5,9],[4,9,5,13,13,22]],
        [[4,4,4,8,12,12],[14,9,5,4,14,14],[14,9,4,5,5,9],[4,9,5,13,13,22]],
        [[4,4,4,9,11,14],[16,10,5,4,17,14],[14,8,4,7,5,6],[4,10,5,15,14,26]]],
    '01,02,13,32': [
        [[4,4,4,8,8,12],[12,8,4,4,12,12],[9,5,4,6,6,9],[14,9,5,4,5,14]],
        [[4,4,4,8,12,12],[12,8,4,4,12,12],[9,5,4,5,5,9],[14,9,5,4,5,14]],
        [[4,4,6,11,14,17],[13,10,4,5,16,13],[11,6,4,6,7,9],[18,11,6,4,5,19]]],
}
def need(x,msg):
    if not x: raise ValueError(msg)

def parse(s):
    return frozenset(tuple(map(int,p)) for p in s.split(','))

def closure(E):
    for _ in range(4):
        E=E | {(i,k) for i,j in E for h,k in E if h==j}
    return E

def pairs(E):
    B=closure(E)
    return {(i,j,k) for i,j in E for k in V if (i,k) in E and (j,k) in B}

def renamed(E,p):
    return frozenset((p[i],p[j]) for i,j in E)

def coverage():
    templates=set()
    for s in TEMPLATES:
        E=parse(s)
        need(E==closure(E) and all(i<j for i,j in E),s)
        templates.update(renamed(E,p) for p in permutations(V))
    tests=[(F,pairs(F)) for F in templates]
    valid=0
    for mask in range(4096):
        E=frozenset(e for k,e in enumerate(ARCS) if (mask>>k)&1)
        if any(i==j for i,j in closure(E)):continue
        valid+=1
        allowed=pairs(E)
        # Missing edges have weight zero. Any extra pair with at least
        # one zero-weight edge is automatic from the individual caps.
        need(any(E<=F and all((i,j,k) in allowed or (i,j) not in E or (i,k) not in E
                              for i,j,k in testsF) for F,testsF in tests),E)
        for i,j,k in allowed:
            need((j,k) in E or any((j,h) in E and (h,k) in E and h not in (i,j,k)
                                   for h in V), (E,i,j,k))
    need(valid==543,valid)
    print('PASS:',valid,'DAGs covered')

def check(s,W):
    E=parse(s)
    need(len(W)==3,s)
    for X in W:
        need(len(X)==4 and all(len(r)==6 and min(r)==4 and all(type(a) is int for a in r)
                               for r in X),s)
    for i in V:
        need(any(all(X[i][g]==4 for X in W) for g in range(6)),(s,i))
    marked=({(0,1)},{(0,2)},E)
    total=0
    for a in product(V,repeat=6):
        P=[[g for g in range(6) if a[g]==i] for i in V]
        def gap(r,i,j,g):
            v=W[r][i]
            return sum(v[h] for h in P[j] if h!=g)-sum(v[h] for h in P[i])+4*int((i,j) in marked[r])
        need(any(gap(0,i,j,g)>=0 and gap(1,i,j,g)>=0 and gap(2,i,j,g)>=1
                 for i,j in ARCS for g in P[j]), (s,a))
        total+=1
    need(total==4096,s)
    print('PASS:',s,total,'assignments')
if __name__=='__main__':
    coverage()
    need(set(VERTICES)=={'01,02,12','01,02,13,32'},'missing family')
    for s,W in VERTICES.items():check(s,W)
