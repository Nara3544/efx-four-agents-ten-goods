#!/usr/bin/env python3
"""Exact affine obstruction replay and graph census; no solver required.
Each triple is (d0, X0, X1); d0 is an absolute deficit, not a ratio.
The row minimum M is constant. The final deficit is M, or 2M for 01.
The same violated deletion must work at both endpoints (weak at the left).
"""
import itertools as it
from collections import Counter

V = tuple(range(4))
R = tuple(range(6))
ARCS = tuple(it.permutations(V, 2))
DATA = {
    '01': (2,
        [[2,2,2,2,2,4],[3,3,3,3,3,2],[3,4,2,8,2,6],[5,2,2,8,3,7]],
        [[2,2,2,2,2,5],[6,5,4,3,3,2],[3,4,2,8,2,7],[5,2,2,8,2,6]]),
    '01,10': (0,
        [[2,2,3,5,8,8],[8,2,3,5,8,8],[7,2,2,5,3,7],[8,3,2,5,2,8]],
        [[2,2,3,6,8,8],[8,2,2,5,7,8],[8,2,2,5,2,8],[8,2,2,5,2,8]]),
    '01,12,20': (0,
        [[2,3,5,8,8,8],[3,2,3,6,6,5],[5,3,2,2,8,8],[2,4,2,6,2,6]],
        [[2,3,4,6,7,8],[2,2,3,6,5,4],[5,4,2,2,8,8],[2,5,2,8,2,8]]),
    '01,12,23,30': (0,
        [[2,2,2,3,5,5],[3,8,2,8,8,5],[3,6,2,6,3,2],[2,2,2,5,3,5]],
        [[2,2,2,3,5,6],[3,7,2,7,8,4],[3,8,3,7,3,2],[2,3,2,6,3,5]]),
    '01,02,12': (2,
        [[4,4,4,6,8,10],[10,4,4,8,12,6],[14,4,9,5,5,14],[5,4,4,9,8,13]],
        [[4,5,5,6,9,12],[13,4,5,10,16,5],[16,4,11,6,4,15],[5,4,4,10,9,16]]),
    '01,02,13,32': (1,
        [[2,2,3,3,5,6],[5,2,3,7,3,8],[5,2,8,3,6,7],[3,5,7,8,3,2]],
        [[2,2,3,3,6,7],[5,2,2,7,2,8],[5,2,8,2,5,3],[3,4,7,8,3,2]]),
}

def require(test, key):
    if not test: raise ValueError(key)

def parse(s):
    E = frozenset(tuple(map(int,t)) for t in s.split(','))
    require(E <= set(ARCS), s)
    return E

def covers(X, Y, E, d, D, P):
    for i,j in ARCS:
        e = int((i,j) in E)
        a = sum(X[i][g] for g in P[j]) - sum(X[i][g] for g in P[i]) + d*e
        b = sum(Y[i][g] for g in P[j]) - sum(Y[i][g] for g in P[i]) + D*e
        for g in P[j]:
            if a-X[i][g] >= 0 and b-Y[i][g] >= 1:
                return True
    return False

def replay(s):
    d, X, Y = DATA[s]
    E = parse(s)
    M = min(X[0])
    require(M > 0 and type(d) is int, s)
    D = 2*M if s=='01' else M
    if s=='01': require(d == M,s)
    elif s in {'01,10','01,12,20','01,12,23,30'}: require(d == 0,s)
    else: require(2*d == M,s)
    for W in (X,Y):
        require(len(W)==4 and all(len(r)==6 and min(r)==M and all(type(v) is int for v in r) for r in W), s)
    for i in V:
        require(any(X[i][g] == Y[i][g] == M for g in R), (s,i))
    n = 0
    for assignment in it.product(V,repeat=6):
        P = [tuple(g for g in R if assignment[g]==i) for i in V]
        require(covers(X,Y,E,d,D,P), (s,assignment))
        n += 1
    require(n == 4096, n)
    print('PASS',s,n,'assignments, absolute deficit',d,'to',D,'(left excluded), minimum',M)

def orbit(s):
    return {frozenset((p[i],p[j]) for i,j in parse(s)) for p in it.permutations(V)}

def census():
    require(set(DATA) == {'01','01,10','01,12,20','01,12,23,30','01,02,12','01,02,13,32'},'graphs')
    tournaments = orbit('01,02,03,12,13,23')
    cycles = set().union(*(orbit(s) for s in DATA if DATA[s][0]==0))
    extra = set().union(*(orbit(s) for s in DATA if s!='01' and DATA[s][0]))
    small,large = Counter(), Counter()
    for k in range(4096):
        E = {e for j,e in enumerate(ARCS) if (k>>j)&1}
        ordered = any(E <= F for F in tournaments)
        require(ordered != any(F <= E for F in cycles),k)
        if ordered:
            small[len(E)] += 1
            if not any(F <= E for F in extra):
                large[len(E)] += 1
    require(tuple(small[j] for j in range(7))==(1,12,60,152,186,108,24), small)
    require(tuple(large[j] for j in range(7))==(1,12,60,128,18,0,0), large)
    print('PASS:',sum(small.values()),'DAGs;',sum(large.values()),'between half (excluded) and one (included)')

if __name__=='__main__':
    for graph in DATA: replay(graph)
    census()
