# Exact sharpness/failure boundaries for the six-good directed-EFX strengthening

## No multiplicative constant larger than one can be guaranteed

Let t≥2 be any real. On six labelled goods 1,2,3,4,5,6 put
```
A = (17, 12, 7,   4,      2,      1)
B = (t,  t+1,t+2, t+4,  2t+7,  2t+8)
C = (1,   2, 4,   7,     12,     20)
D = C.
```
For each t≥2 there are exactly 24 complete EFX₀ allocations, all nonempty. They have maximum possible slack v_B(P_B)−ρ_B(P_A)=t+7. The witness A={1,2}, B={6}, C={3,4}, D={5} attains equality. Thus min v_B=t, and no universal constant c>1 replacing the coefficient 1 can work (take t>7/(c−1)). This is a counterexample to the stronger numerical bound, not to EFX₀ or directed no-envy.

The replay below enumerates the 4^6 assignments. For each nonempty one it forms every EFX₀ inequality as an affine form st+w≥0, intersects these exact rational half-lines with [2,∞), and either rejects the allocation or verifies that its interval is all [2,∞). This exhausts *real* t, not just sample points. On each surviving allocation the slack is one known affine form because B's singleton order is fixed. An empty recipient with these strictly positive values would envy any positive singleton trim, necessarily present because six labels cannot fit into three singleton blocks.

## Giving a prescribed A singleton is too strong

The second replay uses A=(2,1,1,1,1,2), B=D=(1,3,1,1,4,1), C=(1,3,1,1,1,1). There are 36 EFX₀ allocations and none gives A a singleton. A simple yes-instance is A={4,6}, B={5}, C={1,3}, D={2}. Again this refutes only a methodological shortcut.

## Replay (executed, both PASS)

```python
#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as F
N=range(4); G=range(6)
def blocks(a):
    return [tuple(g for g in G if a[g]==i) for i in N]

# Affine forms (slope, intercept), exact over all real t>=2.
A=[(0,x) for x in [17,12,7,4,2,1]]
B=[(1,0),(1,1),(1,2),(1,4),(2,7),(2,8)]
C=[(0,x) for x in [1,2,4,7,12,20]]
V=[A,B,C,C]
def diff(i,P,Q):
    return tuple(sum(V[i][g][k] for g in P)-sum(V[i][g][k] for g in Q) for k in (0,1))
def constraints(A):
    for i in N:
        for j in N:
            if i!=j:
                for g in A[j]:
                    yield diff(i,A[i],tuple(x for x in A[j] if x!=g))
def bounds(C):
    lo,hi=F(2),None
    for s,t in C:
        if s==0 and t<0:return None
        if s>0:lo=max(lo,F(-t,s))
        if s<0:
            q=F(-t,s)
            hi=q if hi is None else min(hi,q)
    return None if hi is not None and lo>hi else (lo,hi)
valid=[]
for a in product(N,repeat=6):
    P=blocks(a)
    if any(not b for b in P):
        # Strictly positive: an empty row cannot cover any nonsingleton trim.
        continue
    E=bounds(constraints(P))
    if E is None:continue
    l,u=E
    assert l==2 and u is None
    valid.append(P)
    # The largest B-trim of A removes A's smallest label under this row order.
    z,w=diff(1,P[1],P[0][1:])
    assert z<=1 and (z-1)*l+w<=7
assert len(valid)==24
P=[(0,1),(5,),(2,3),(4,)]
assert P in valid
assert diff(1,P[1],P[0][1:])==(1,7)
print('PASS: 24 EFX assignments for every t>=2; best slack t+7; min B value t.')

# Separate compact obstruction for prescribing A singleton.
vals=[[2,1,1,1,1,2],[1,3,1,1,4,1],[1,3,1,1,1,1],[1,3,1,1,4,1]]
V=[[(0,u) for u in r] for r in vals]
count=0
for a in product(N,repeat=6):
    P=blocks(a)
    if all(t>=0 for s,t in constraints(P)):
        count+=1
        assert len(P[0])!=1
assert count==36
print('PASS: 36 EFX assignments, none gives A a singleton.')

```
