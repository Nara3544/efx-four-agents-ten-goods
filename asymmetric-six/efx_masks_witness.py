"""Exact graph census and integer-witness replay. Run python3 efx_masks_witness.py."""
from collections import Counter
from itertools import permutations, product
V = range(4)
arcs = tuple(permutations(V,2))
full = ["10,20,30","01,02,31","01,02,30","01,12,23","01,12,32","10,12,13"]
trim = ['01,02,13,23','01,02,31,32','01,12,31']
bad = {
    'full': {
        '01,10': [[4,3,3,3,2,1],[1,5,4,4,2,1],[5,1,1,1,3,5],[3,1,1,1,1,3]],
        '01,02,12': [[8,6,4,3,3,3],[2,5,2,4,2,2],[1,2,3,5,1,3],[5,1,1,1,1,3]],
        '01,02,13': [[5,4,2,2,2,1],[1,5,4,2,2,1],[5,1,1,1,1,3],[2,2,4,2,1,3]],
        '01,12,20': [[5,3,3,3,1,1],[9,3,3,3,1,5],[5,3,3,3,1,4],[1,1,1,1,3,4]],
        '01,12,31': [[11,7,6,3,3,1],[7,2,5,2,4,2],[4,3,1,1,5,3],[11,1,6,3,3,7]],
        '01,02,31,32': [[5,3,3,1,1,1],[5,1,1,3,1,1],[1,1,3,1,5,1],[1,3,1,3,5,1]],
        '01,12,23,30': [[5,4,4,1,1,1],[1,4,4,1,1,1],[1,4,4,1,1,1],[4,5,6,1,1,1]],
    },
    'trim': {
        '01,02,12': [[8,6,4,3,3,3],[2,5,2,2,2,4],[3,1,3,1,2,4],[5,1,3,1,1,1]],
        '01,12,20': [[3,3,2,2,2,2],[2,1,1,1,2,2],[5,7,3,3,6,5],[1,5,1,3,1,1]],
        '01,02,13,32': [[4,3,3,2,2,2],[6,5,2,2,2,5],[1,5,3,3,1,5],[5,7,2,2,2,6]],
        '01,12,23,30': [[5,3,2,2,2,2],[2,5,2,2,5,2],[2,5,2,2,3,2],[5,3,3,3,7,3]],
        '01,10': [[7,5,4,4,2,2],[4,2,2,2,5,2],[1,6,3,1,5,1],[1,7,3,1,5,1]],
    },
}
def need(b,what):
    if not b: raise ValueError(what)
def parse(t):
    E = frozenset(tuple(map(int,s)) for s in t.split(','))
    need(E <= set(arcs) and len(E)==len(t.split(',')),t)
    return E
def orbit(e):
    return {frozenset((p[i],p[j]) for i,j in parse(e)) for p in permutations(V)}
def graphcheck(mode):
    good = full+(trim if mode=='trim' else [])
    G = set().union(*(orbit(t) for t in good))
    B = set().union(*(orbit(t) for t in bad[mode]))
    total=Counter()
    for a in product((0,1),repeat=12):
        E=frozenset(e for e,x in zip(arcs,a) if x)
        yes=any(E<=F for F in G)
        no=any(F<=E for F in B)
        need(yes!=no,('coverage failure',E))
        if yes: total[len(E)] += 1
    need(not any(D<F for D in B for F in B),'nonminimal obstruction')
    print(mode,'universal graphs by size',sorted(total.items()),'total',sum(total.values()))
def score(v,S): return sum(v[g] for g in S)
def pass_efx(vals,P):
    return all(score(vals[i],P[i]) >= score(vals[i],P[j])-vals[i][g]
               for i,j in arcs for g in P[j])
def replay(t,rows,mode):
    E=parse(t)
    need(len(rows)==4 and all(len(r)==6 and min(r)>0 and all(type(x)==int for x in r) for r in rows),'witness')
    extended=[r+[max(r)+min(r)*int((i,j) in E) for j in V] for i,r in enumerate(rows)]
    for i,r in enumerate(extended):
        need(r[6+i]==max(rows[i]),'anchor bound')
        need(all(((r[6+j]>r[6+i])==((i,j) in E)) and r[6+j]-r[6+i]<=min(r[:6]) for j in V),'gap')
    ordinary=0; successes=0; anchored=0; distinct=0
    for a in product(V,repeat=6):
        P=[[g for g,b in enumerate(a) if b==i] for i in V]
        distinct+=1
        if pass_efx(rows,P):
            ordinary+=1
            if mode=='full':
                successes+=all(score(rows[i],P[i])>=score(rows[i],P[j]) for i,j in E)
            else:
                successes+=all(score(rows[i],P[i])>=score(rows[i],P[j])-rows[i][g]+min(rows[i]) for i,j in E for g in P[j])
        if mode=='trim':
            Q=[B+[6+i] for i,B in enumerate(P)]
            anchored+=pass_efx(extended,Q)
    need(distinct==4096 and ordinary>0 and successes==0 and anchored==0,(t,ordinary,successes,anchored))
    print(mode,t,'ordinary',ordinary,'protected',successes,'fixed anchors',anchored if mode=='trim' else 'n/a')
for mode in bad:
    graphcheck(mode)
    for t,rows in bad[mode].items(): replay(t,rows,mode)
