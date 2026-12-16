# Six-good EFX₀ can protect two nonopposite directed comparisons (exact solver replay)

## Statement

Fix four nonnegative additive valuations on six labelled goods, and choose any two distinct directed edges i→j, i≠j. If these are not the mutually opposite pair i→j and j→i, then some complete EFX₀ allocation P satisfies v_i(P_i)≥v_i(P_j) for both edges. There is no such universal guarantee for an opposite pair. A single edge was already understood separately. Status: exact generated QF_LRA by libz3 4.13.3.0, with five templates rerun; the independent audit of the one-edge theorem does not establish these extra comparisons. No publication.

By relabelling, one edge is 1→0. Up to isomorphism, the second is exactly one of: 1→2 (common source), 2→0 (common sink), 2→3 (disjoint), 0→2 (path; reverse choice of the first edge covers the opposite orientation of a path), 0→1 (opposite). Sorting row 1 by permuting goods is allowed in every template. For each surjection, add another disjunct for failure of that directed inequality, joining the previous EFX₀ failures with failure of either directed condition. A profile obstructing their conjunction must satisfy the clause for each surjection. The same row normalization, strictly positive dense approximation, and nonempty-block argument as in the one-edge theorem apply, preserving arbitrary zero-valued goods and ties. All positive claims come from UNSAT of the actual all-surjection formula for their edge template; existence in a different template is not used as evidence. `efx_six_good_two_directed_replay.py` replays these with environment PAT=single,doubleout,doublein,disjoint,chain,mutual, producing −1 for the first five and +1 for mutual.

## Anchor consequence covering more than one favorite pattern

Take four distinct anchors q_i in a four-agent, ten-labelled-good profile, and write R for the six remaining goods. For each row i, put m_i=min_{g∈R} v_i(g), and suppose both of the following hold:
1. v_i(q_i) ≥ max_{g∈R} v_i(g) for every i.
2. The directed deficit graph E={i→j : i≠j and v_i(q_j)>v_i(q_i)} has at most two edges and no opposite pair; for each such edge, v_i(q_j)−v_i(q_i) ≤ m_i.

Then a complete EFX₀ allocation with each q_i in its prescribed row exists. To see it, choose EFX₀ on R protecting all directed edges in E. If a rival anchor is deleted from a nonempty augmented block, the own anchor covers any one residual item of that rival block by condition 1, and residual EFX₀ covers the rest. If a rival residual item is deleted, use residual EFX₀ plus own-anchor dominance for i→j not in E. For an edge i→j in E, its full residual block is already weakly covered in row i; deletion removes an item worth at least m_i, paying the anchor deficit. If the rival residual block is empty then the only deletion removes its anchor and exposes the empty set. This proves every comparison with no need to optimize residual allocation on ten goods.

Examples:
* 2+2: let A,B favor x and C,D favor y. Assign q_A=x, q_C=y, and choose distinct residual runners-up p,q for B,D respectively. If each runner-up dominates every good except the corresponding row's own favorite, then the only possible deficit edges are B→A and D→C (disjoint). Provided their deficits do not exceed the corresponding residual minima, the conclusion holds without assuming any cap on residual pairs.
* 3+1: let A,B,C favor x and D favor y. Choose q_A=x, q_D=y, q_B=p, q_C=q for distinct residual runners-up p,q. If each runner-up dominates every good except x in its own row, the only possible edges are B→A and C→A (common sink). Again require deficits no larger than each row's residual minimum. This is different from the existing one-flexible-y theorem and does not require its residual pair cap.
* 2+1+1: the prior one-edge near-runner-up implication is the subcase with edges B→A only, though the general graph criterion also permits one extra small deficit, including a chain or a common source.

## Exact mutual obstruction

On six goods let A=B=(1,1,1,1,3,5), C=(1,1,2,1,1,1), D=(1,1,1,1,1,1). On the 4^6 labelled assignments, exactly 68 are EFX₀. Of these, 34 satisfy A→B and 34 satisfy B→A, but none satisfy both. This does not refute EFX₀. The arithmetic below independently enumerates the falsifier; positive results still rely on exact QF_LRA, not on sample checks.
```python
from itertools import product
M = range(6)
N = range(4)
V = [(1,1,1,1,3,5), (1,1,1,1,3,5), (1,1,2,1,1,1), (1,1,1,1,1,1)]
v = lambda i,B: sum(V[i][g] for g in B)
counts = [0,0,0,0]
for a in product(N,repeat=6):
    P = [tuple(g for g in M if a[g]==i) for i in N]
    if not all(v(i,P[i]) >= v(i,(h for h in P[j] if h!=g))
               for i in N for j in N if i!=j for g in P[j]):
        continue
    A = v(0,P[0]) >= v(0,P[1])
    B = v(1,P[1]) >= v(1,P[0])
    counts[0]+=1
    counts[1]+=A
    counts[2]+=B
    counts[3]+=A and B
assert counts == [68,34,34,0]
print('PASS',counts)
```
