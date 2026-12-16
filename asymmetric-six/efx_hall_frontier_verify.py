"""Exact threshold characterization of Hall-near anchors.
All entries may be any totally ordered nonnegative reals supporting subtraction.
The direct function is an independent 210-set reference.
"""
from itertools import combinations, permutations, product
G=tuple(range(10)); I=tuple(range(4))
P=tuple(permutations(I)); Q=tuple(combinations(G,4))
R=tuple(tuple(g for g in G if g not in W) for W in Q)
H=tuple(tuple(i for i in I if (bits>>i)&1) for bits in range(1,16))
def graph(rows,W,V):
    return tuple(frozenset(g for g in W if r[g]>=max(max(r[h]for h in V),max(r)-min(r[h]for h in V)))for r in rows)
def hall(B):
    return all(len(set().union(*(B[i]for i in S)))>=len(S)for S in H)
def direct(rows):
    for W,V in zip(Q,R):
        B=graph(rows,W,V)
        if hall(B):return W,B
    return None
def threshold(rows,delta=1):
    if not 0<=delta:raise ValueError('negative coefficient')
    opts=[]
    for r in rows:
        f=max(r)
        choices={}
        for u in sorted(set(r),reverse=True):
            # Choose representative value u. All goods strictly above it
            # must be anchors, and goods below (f-u)/delta cannot be residual.
            above=frozenset(g for g in G if r[g]>u)
            low=frozenset(g for g in G if u+delta*r[g]<f)
            forced=above|low
            if len(forced)>4:continue
            candidates=frozenset(g for g in G if r[g]>=u)
            choices.setdefault((forced,candidates),u)
        opts.append(tuple(choices))
    for choices in product(*opts):
        F=frozenset().union(*(f for f,_ in choices))
        if len(F)>4:continue
        B=tuple(b for _,b in choices)
        # Assign four agents, and give six dummies the residual; all forced goods
        # must be assigned to a true agent. Hall reduces to two four-row tests.
        for S in H:
            if len(frozenset().union(*(B[i]for i in S)))<len(S):break
        else:
            if any(len(F-frozenset().union(*(B[i]for i in S)))>4-len(S)for S in H):continue
            # Recover one candidate matching only after satisfying both tests.
            for a in product(*B):
                if len(set(a))==4 and F<=set(a):return tuple(a),B
            raise AssertionError('Hall tests passed but no witness')
    return None
def is_efx(rows,A):
    return all(sum(r[g]for g in A[i])>=sum(r[g]for g in B)-min((r[g]for g in B),default=0)for i,r in enumerate(rows)for B in A)
def row_flags(r):
    x=sorted(r,reverse=True); A=x[0]
    a,b,c,d,e,f=x[-6:]
    L=min(max(d+e+f,a+b),max(b+e+f,a+c),max(a+e+f,b+c),max(b+c+f,a+d),max(b+c+d,a+e))
    return {'top':tuple(g for g in G if r[g]==A),'cap':A>=x[1]+x[2],'reg':sum(x[-3:])>=sum(x[:2]),'floor':A<=L and A<=c+d+e+f}
def frontier(rows):
    flags=tuple(map(row_flags,rows))
    if any(sum(row[g]==min(row)for row in rows)>=3 for g in G):return False
    if any(x['reg'] for x in flags):return False
    if all(x['cap'] for x in flags):return False
    if all(x['floor'] for x in flags):return False
    # Exclude every published pair-cap regime using stronger test:
    # any 2 rows can be simultaneously given a common designated favorite
    # that dominates all 2-sets outside the chosen favorite labels.
    tops=tuple(x['top'] for x in flags)
    if hall(tuple(map(frozenset,tops))):return False
    for prefs in product(*tops):
        rem=tuple(g for g in G if g not in prefs)
        caps=[rows[i][prefs[i]]>=sum(sorted((rows[i][g] for g in rem),reverse=True)[:2])for i in I]
        if sum(caps)>=2:return False
    if len(set(zip(*rows)))<=5:return False
    if any(len({tuple(t for j,t in enumerate(c)if j!=i)for c in zip(*rows)})<=5 for i in I):return False
    return threshold(rows) is None

def bottom_fail(A):
    for I1 in combinations(I,3):
        for k in range(1,5):
            for R0 in combinations(G,k):
                if all(max(A[i][g]for g in R0)<=min(A[i][h]for h in G if h not in R0)for i in I1):
                    return False
    return True

WITNESS=[[2,3,2,2,1,1,1,1,5,3],[3,2,1,1,3,3,1,1,5,1],[3,3,2,3,3,2,2,3,2,1],[2,2,3,3,1,2,3,3,2,3]]
ALLOCATION=((0,1,2),(3,8),(4,7),(5,6,9))
def verify():
    A=WITNESS
    assert threshold(A) is None
    assert direct(A) is None
    assert frontier(A)
    assert is_efx(A,ALLOCATION)
    assert sorted(g for B in ALLOCATION for g in B)==list(G)
    assert bottom_fail(A)
    assert all(sum(g in row_flags(row)['top']for row in A)<=2 for g in G)
    def max_card(W,V):
        B=graph(A,W,V)
        return max(sum(a[i] in B[i]for i in I)for a in permutations(W))
    from collections import Counter
    d=Counter(max_card(W,V)for W,V in zip(Q,R))
    assert d=={1:2,2:132,3:76}
    # Deterministic differential validation of the two algorithms, including ties and zeros.
    from random import Random
    rng=Random(743103)
    for k in (0,1,2,3,4,5,8,12,25,80):
        for _ in range(30):
            A=[[rng.randrange(k+1)for g in G]for i in I]
            a=threshold(A)
            assert bool(a)==bool(direct(A))
            if a:
                w=a[0]
                V=[g for g in G if g not in w]
                assert all(w[i]in B for i,B in enumerate(graph(A,w,V)))
    print('PASS 210 anchor sets, 300 differential-test profiles; maximum-matching histogram', sorted(d.items()))
    print('The positive witness has an ordinary EFX0 allocation:', ALLOCATION)

def limits(rows):
    O=[]
    for r in rows:
        H0=max(r)
        L=[]
        for u in sorted(set(r),reverse=True):
            F=frozenset(g for g in G if r[g]>u or u+r[g]<H0)
            C=frozenset(g for g in G if r[g]>=u)
            if len(F)<=4:L.append((F,C))
        O.append(L)
    assert hall(tuple(C[-1][1] for C in O))
    possible=[]
    for W in product(*O):
        F=set().union(*(X for X,_ in W))
        C=tuple(C for _,C in W)
        if len(F)<=4 and hall(C):possible.append((F,C))
    return possible

def check_boundaries():
    A,B=[[[1,1,1,1,1,1,1,1,1,3],[1,1,1,1,1,1,1,1,1,1],[1,2,1,2,2,4,2,2,1,6],[1,1,1,1,1,1,1,1,1,1]],[[2,2,2,1,5,1,1,2,7,2],[1,2,1,1,1,1,1,1,1,1],[1,2,1,1,1,1,1,1,1,1],[1,1,1,1,1,1,1,1,3,1]]]
    assert direct(A) is None and direct(B) is None
    assert threshold(A) is None and threshold(B) is None
    assert not limits(B)
    L=limits(A)
    assert len(L)==1
    F,C=L[0]
    assert F=={0,2,8,9} and C[0]|C[2]=={5,9}
    assert len(F-(C[0]|C[2]))>2

def check_singleton_boundary():
    A=[[14,8,11,11,1,1,8,1,1,1],[14,1,1,1,1,9,11,1,10,9],[9,1,8,5,4,6,4,2,5,5],[9,9,2,3,4,4,1,7,6,6]]
    assert frontier(A) and bottom_fail(A)
    assert is_efx(A,((0,),(3,5,8),(2,6),(1,4,7,9)))
    def test(holder):
        O=tuple(i for i in I if i!=holder)
        V=[[sum(row[g]for g in G if b>>g&1)for b in range(1024)]for row in A]
        T=[[V[i][b]-min((row[g]for g in G if b>>g&1),default=0)for b in range(1024)]for i,row in enumerate(A)]
        d={}
        for z in product(O,repeat=9):
            B=[1 if i==holder else 0 for i in I]
            for g,i in enumerate(z,1):B[i]|=1<<g
            if all(V[i][B[i]]>=max(T[i][b]for b in B)for i in I):
                sh=tuple(sorted(b.bit_count()for b in B))
                d[sh]=d.get(sh,0)+1
        return d
    x,y=test(0),test(1)
    assert x.get((1,3,3,3),0)==0 and x.get((1,2,3,4),0)>0 and y=={}
    print('PASS shared-favorite singleton scope',x,y)

    # This other witness defeats every possible singleton holder, not merely each forced owner.
    A=[[5,3,1,1,3,3,1,1,1,3],[5,1,3,1,3,1,1,3,3,1],[5,6,5,8,1,3,3,6,3,6],[8,4,3,8,1,5,7,7,6,7]]
    assert frontier(A) and bottom_fail(A)
    assert is_efx(A,((0,1,5),(2,4),(3,7),(6,8,9)))
    for i in range(2):
        row=A[i]
        assert row[0]==5 and max(row[1:])==3 and sum(x==1 for x in row)==5
    assert all(test(i)=={} for i in I)
    print('PASS complete singleton obstruction (4 * 3**9 assignments), ordinary EFX0 exists')

def check_tier_boundaries():
    common=(5,3,3,3,3,1,1,1,1,1)
    A=(common,common,(6,5,4,8,7,8,8,9,9,8),(7,5,1,1,9,2,8,4,5,4))
    assert frontier(A) and bottom_fail(A)
    assert is_efx(A,((0,5,6),(1,2),(3,7),(4,8,9)))
    v=(1,4,1,1,1,1,1,1,1,1)
    A=(common,common,v,v)
    assert is_efx(A,((0,2),(3,4),(1,5),(6,7,8,9)))
    R=range(10)
    Q=[]
    for sizes in sorted(set(permutations((2,2,3,3)))):
        for U in combinations(R,sizes[0]):
            U1=tuple(g for g in R if g not in U)
            for V in combinations(U1,sizes[1]):
                V0=tuple(g for g in U1 if g not in V)
                for W in combinations(V0,sizes[2]):
                    X=tuple(g for g in V0 if g not in W)
                    Q.append((U,V,W,X))
    n=0
    weights=[tuple(sum(row[g]for g in R if b>>g&1)for b in range(1024))for row in A]
    trims=[tuple(weights[i][b]-min((row[g]for g in R if b>>g&1),default=0)for b in range(1024))for i,row in enumerate(A)]
    for q in Q:
        p=[sum(1<<g for g in B)for B in q];n+=1
        assert any(weights[i][p[i]]<max(trims[i][b]for b in p)for i in I)
    assert n==151200
    print('PASS common-tier complement and 2233 boundary, checked',n,'partitions')
if __name__=='__main__':
    verify()
    check_tier_boundaries()
    check_singleton_boundary()
    check_boundaries()
    print('PASS capacity and compulsory-label separation witnesses')

