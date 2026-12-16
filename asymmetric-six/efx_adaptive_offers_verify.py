"""Exact exhaustive adaptive offer checker for a fixed triple of known additive rows."""
from functools import cache
from itertools import product,permutations
from collections import Counter
G=tuple(range(10)); I=tuple(range(4)); FULL=(1<<10)-1
def need(c,what='check failed'):
    if not c: raise ValueError(what)
@cache
def unpack(b):return tuple(g for g in G if b>>g&1)
@cache
def trims(b):return tuple(b^(1<<g)for g in unpack(b))
@cache
def down(b):
    u=b;l=[]
    while u:l.append(u);u=(u-1)&b
    return tuple(l+[0])
def partitions(positive):
    def rec(S,n):
        if n==1:yield (S,);return
        h=S&-S;R=S^h;B=R
        while True:
            if (R^B).bit_count()>=n-1:
                for Q in rec(R^B,n-1):yield (B|h,)+Q
            if not B:return
            B=(B-1)&R
    if positive:yield from rec(FULL,4)
    else:
        for n in range(1,5):
            yield from (q+(0,)*(4-n) for q in rec(FULL,n))
def exact_menus(rows,old=False,force_nonempty=False):
    # Inputs positive ⇒ complete EFX with zero-sized block might still be
    # possible if the fourth *unknown* row is identically zero, so by default
    # include such offers. Old closure comparison restricts to nonempty only.
    V=[tuple(sum(r[g]for g in unpack(b))for b in range(FULL+1))for r in rows]
    T=[tuple(max((W[q]for q in trims(b)),default=0)for b in range(FULL+1))for W in V]
    by={}; oldA={}
    for P in partitions(force_nonempty):
        masks=[]
        for i in range(3):
            tau=max(T[i][b]for b in P)
            masks.append(tuple(j for j,g in enumerate(P)if V[i][g]>=tau))
        if any(not S for S in masks):continue
        for owners in product(*masks):
            if len(set(owners))<3:continue
            k=next(i for i in I if i not in owners)
            B=P[k]; D=frozenset(t for j in owners for t in trims(P[j]))
            by.setdefault(B,{}).setdefault(D,tuple(P[j]for j in owners)+(B,))
        if old and 0 not in P:
            for cutter in masks[2]:
                if all(any(a in masks[0] and b in masks[1]for a,b in permutations(
                           tuple(i for i in I if i not in (cutter,take))))
                       for take in I if take!=cutter):
                    F=frozenset(b for j,b in enumerate(P)if j!=cutter)
                    oldA.setdefault(F,set()).add(frozenset(trims(P[cutter])))
    return by,oldA
def cull(menu):
    U=set(menu);R0=[];gone={}
    while U:
        D={t for b in U for t in down(b)}
        N={b for b in U if any(q<=D for q in menu[b])}
        R0.append(len(U))
        if N==U:return U,R0+[len(U)],None
        for b in U-N:gone[b]=len(R0)-1
        U=N
    horizon=len(R0)
    τ={}
    for r in range(horizon+1):
        U1={t for b,q in gone.items()if q>=r for t in down(b)}
        for t in range(FULL+1):
            if t not in U1 and t not in τ:τ[t]=r
    W=[horizon-τ[t]for t in range(FULL+1)]
    need(W[0]==0 and min(W)==0,'normalization')
    need(all(W[b]>=W[t]for b in range(FULL+1)for t in down(b)),'monotonicity')
    need(all(all(W[b]<max((W[t]for t in q),default=0) for q in P)for b,P in menu.items()),'not defeating')
    return set(),R0+[0],W
def old_cull(old):
    U=set(old); res=[]
    while U:
        D={t for F in U for b in F for t in down(b)}
        N={F for F in U if any(p<=D for p in old[F])}
        res.append(len(U))
        if U==N:return res+[len(U)]
        U=N
    return res+[0]
def old_failure_cases():
    A=(5,3,3,3,3,1,1,1,1,1)
    B=(5,3,3,3,1,3,1,1,1,1)
    def tier(z,h,m,l):return tuple(h if c==5 else m if c==3 else l for c in z)
    C0=(A,A,(2590,1151,1151,1151,1151,2302,575,481,480,479))
    C1=(tier(A,11,6,2),tier(B,11,6,2),(281,117,117,117,83,83,215,50,49,49))
    C2=(tier(A,9,6,2),tier(B,11,6,2),(6311,3523,2325,2321,1927,1992,5180,660,199,138))
    for A,oc,nc in zip((C0,C1,C2),(717,486,483),(135,127,127)):
        E,old=exact_menus(A,old=True,force_nonempty=True)
        S,d,_=cull(E)
        need(old_cull(old)==[oc,0],('old closure unexpected',old_cull(old)))
        need(d==[nc,nc],('adaptive closure unexpected',d))
        print('PASS old plans culled',oc,'adaptive offers all survive',nc)
    # Pure abstract losing fixture also checks actual rank indices and zero normalization.
    # At t=0 singleton a is removed for missing singleton c. At t=1 singleton b
    # loses its requirement a. The constructed chooser has w(c)>w(a)>w(b).
    E={1:{frozenset([4]):None},2:{frozenset([1]):None}}
    S,stats,w=cull(E);need(not S and stats==[2,1,0]and (w[0],w[1],w[2],w[4])==(0,1,0,2),'abstract witness')
    print('PASS abstract two-round monotone defeating witness')

def four_offer_boundary():
    from itertools import combinations
    A=[[34,89,12,100,34,56,34,34,78,12],[67,12,67,23,23,67,45,1,89,56],[89,23,1,78,89,89,78,89,1,12]]
    E,_=exact_menus(A) # Includes candidate empty offer and empty known bundles.
    U,d,_=cull(E)
    need(d==[161,161]and len(U)==len(E)==161,'menu census')
    # Every menu can drop comparable strict suboffers while preserving coverage.
    # Enumerate *all* antichains of size <=3, not only the inclusion-maximal feasible offers.
    def closed(S):
        D={t for b in S for t in down(b)}
        return all(any(R<=D for R in E[b])for b in S)
    counts=[]
    for n in (1,2,3):
        count=0
        for S in combinations(sorted(E),n):
            if any(a&b in (a,b)for a,b in combinations(S,2)):continue
            count+=1
            need(not closed(S),('unexpected small closed menu',S))
        counts.append(count)
    need(counts==[161,11984,564646],('antichain census',counts))
    def bmask(B):return sum(1<<g for g in B)
    witness=(
        ((1,5,9),(6,7,8),(2,3,4),(0,)),
        ((1,5,9),(0,8),(6,7),(2,3,4)),
        ((1,5,9),(0,2),(3,4),(6,7,8)),
        ((2,3,4),(0,8),(6,7),(1,5,9)),
    )
    S={bmask(P[3]) for P in witness}
    D={t for b in S for t in down(b)}
    need(len(S)==4 and closed(S),'four-offer menu')
    for P in witness:
        need(sorted(g for block in P for g in block)==list(G),'witness allocation')
        for i in range(3):
            own=sum(A[i][g]for g in P[i])
            need(all(own>=sum(A[i][g]for g in P[j]if g!=h)for j in I if i!=j for h in P[j]),'known-owner trim')
            need(all(t in D for t in trims(bmask(P[i]))),'unsupported witness trim')
    print('PASS positive integer profile requires exactly four adaptive offers',counts)

def size_six_boundary():
    A=((75,33,20,8,3,2,1,1,1,1),
       (73,37,16,5,3,2,1,1,1,1),
       (71,48,18,8,4,1,1,1,1,1))
    E,_=exact_menus(A)
    U,d,_=cull(E)
    need(d==[131,11,11],('full closure census',d))
    R=sum(1<<g for g in range(3,10))
    need(R in U and R.bit_count()==7,'residual must be available')
    small={b:Q for b,Q in E.items()if b.bit_count()<=5}
    V,n,w=cull(small)
    need(not V and w is not None,'expected loss without size six')
    # A singleton menu {R} is enough: known singletons 0,1,2 are EFX toward R.
    Z={R:E[R]}
    need(cull(Z)[0]=={R},'singleton offer family is valid')
    # Occupied size 8 impossible with 3 positive known rows needing nonempty.
    need(max(b.bit_count()for b in U)==7,'largest offer bound')
    B,c6,_=cull({b:Q for b,Q in E.items()if b.bit_count()<=6})
    need(B and c6==[130,10,10]and n==[123,0],'six-offer sharpness')
    print('PASS largest block in a universal menu must be at least six; cap-five/cap-six rounds',n,c6)
if __name__=='__main__':
    old_failure_cases()
    four_offer_boundary()
    size_six_boundary()
