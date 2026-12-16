
from itertools import product,permutations
# All bundle partitions via restricted-growth strings; exact nonnegative integer arithmetic.
def partition_walk(n=10,k=4):
    def walk(i,B):
        if i==n:
            if len(B)==k:yield tuple(tuple(X) for X in B)
            return
        for j in range(min(len(B)+1,k)):
            if j==len(B):
                B.append([i])
                if n-i-1>=k-len(B):yield from walk(i+1,B)
                B.pop()
            else:
                B[j].append(i)
                if n-i-1>=k-len(B):yield from walk(i+1,B)
                B[j].pop()
    return walk(0,[])


def eligible(P,X):
    A=0
    v=[sum(X[g] for g in B) for B in P]
    threshold=max(a-min(X[g] for g in B) for a,B in zip(v,P))
    for j,val in enumerate(v):
        if val>=threshold:A|=1<<j
    return A


def robust_cut_menu(k=0):
    X,Y=[5,3,3,3,3,1,1,1,1,1],[5]+[3 if g in set(range(1,1+k))|set(range(5,9-k)) else 1 for g in range(1,10)]
    E=[]
    for P in partition_walk():
        M=[eligible(P,row) for row in (X,Y)]
        if not M[0] or not M[1] or (M[0]|M[1]).bit_count()<3:continue
        J=[[] for _ in range(4)]
        for i in range(4):
          for j in range(4):
            if i==j:continue
            S=15^((1<<i)|(1<<j));a,b=M[0]&S,M[1]&S
            if a and b and (a|b).bit_count()==2:J[i].append(j)
        for i in range(4):
            if len(J[i])==3:E.append((i,P))
    return E

def accept(R,i,P):
    own=sum(R[g] for g in P[i])
    return all(own>=sum(R[g] for g in A)-min(R[g] for g in A) for A in P if A!=P[i])

# Cutter sees its own row only, picks an acceptable assigned part preserving known flexibility.
# Then unqueried agent's offer menu is all three other blocks, each of which can be taken.
# To ensure unqueried agent is EFX, arrange across menu that every trimmed known block
# and every trimmed cutter block is a subset of at least one offered block.

def check(E,R):
    C=[(i,P) for i,P in E if accept(R,i,P)]
    Z={a for i,P in C for j,a in enumerate(P) if j!=i}
    M=set()
    for i,P in C:
       for j,B in enumerate(P):
          if i==j:continue
          S=set(B)
          M|={tuple(sorted(S-{g})) for g in B}
    need={tuple(sorted(set(P[i])-{g})) for i,P in C for g in P[i]}
    def covered(S):
        return any(set(S)<=set(B) for B in Z)
    bad={v for v in need if not covered(v)}
    # A nonclosed cut can be removed, requiring simultaneous prune, since it never
    # guarantees last chooser will pass globally. Iterate support until fixed point.
    while bad and C:
        C=[(i,P) for i,P in C if all(tuple(g for g in P[i] if g!=b) not in bad for b in P[i])]
        Z={a for i,P in C for j,a in enumerate(P) if j!=i}
        need={tuple(sorted(set(P[i])-{g})) for i,P in C for g in P[i]}
        bad={v for v in need if not covered(v)}
    return C


# Show the sharp failure of single prepared partition for overlap zero, and
# of full closure for identical middle tiers. These are restricted menu failures.
from collections import Counter
def generalized(H,M,k):
    def row(mid):return [H]+[M if g in mid else 100 for g in range(1,10)]
    X,Y=row(set(range(1,5))),row(set(range(1,k+1))|set(range(5,9-k)))
    E=[]
    for P in partition_walk():
      u,v=eligible(P,X),eligible(P,Y)
      for i in range(4):
          if all(j==i or (lambda S:bool(u&S and v&S and ((u|v)&S)==S))(15^((1<<i)|(1<<j))) for j in range(4)):
            E.append((i,P))
    return E

if __name__=='__main__':
    E=robust_cut_menu(0)
    W=[23,248,208,10,10,142,80,18,18,18] # 4 times a rational cutter model
    Eset=set(E)
    robustP={P for i,P in E if all((k,P) in Eset for k in range(4))}
    assert len(robustP)==216
    assert all(sum(accept(W,i,P) for i in range(4))<=1 for P in robustP)
    assert check(E,W), 'full closure must handle this smaller menu failure'
    E4=robust_cut_menu(4)
    X=[2590,1151,1151,1151,1151,2302,575,481,480,479]
    C=check(E4,X)
    assert not C, 'expected identical-tier failure of this restricted closure'
    print("PASS: overlap0 single-cut fails but full closure succeeds; overlap4 full closure fails for this cutoff family")

    for H,W in [(499,(242,412,102,102,72,342,205,205,204,481)),(501,(671,334,169,169,169,112,112,112,110,446))]:
        E=generalized(H,300,0)
        assert not check(E,W)
        print('PASS restriction falters at',H,300,100,len(E),'plans',flush=True)
