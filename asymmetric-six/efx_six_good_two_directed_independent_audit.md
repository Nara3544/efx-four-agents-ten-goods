# Independent audit: two directed no-envy comparisons on six goods

**Verdict: PASS, with solver-dependence stated.** An independent QF_LRA formula generator, `efx_six_good_two_directed_independent.py`, reproduced UNSAT for all four nonopposite edge patterns and SAT for the mutual pattern. Exact mutual obstruction and the mathematical anchored lift were independently verified. This is a trusted-Z3 computation, not a solver-free proof certificate and not unrestricted EFX₀ on ten goods.

## Edge taxonomy

Two edges are distinct and loops are forbidden. If their supports use two vertices, they are opposite. If they use three, they share exactly one vertex. That vertex is either the source of both, the target of both, or the head of one and tail of the other (a directed path). If they use four, the edges are disjoint. Thus exactly the five cases in the manuscript occur. Relabeling vertices sends every case to the listed representative. For a path, relabeling uses the first edge in path order as 1→0; the pair of protected comparisons is unordered, so this involves no extra hypothesis. The independent exhaustive S₄ canonization below assigns all 66 unordered pairs to orbits of sizes 12,12,12,24,6, respectively.

## Formula and outcomes

The independent generator enumerates each labeled A, B, C block by nested subset choices and assigns the remaining labels to D. It generated 1,560 unique surjections (480 shape 1+1+1+3, 1,080 shape 1+1+2+2). It explicitly includes singleton-to-empty comparisons. For each allocation take all weak EFX₀ inequalities and both full directed no-envy inequalities, then require the negation of this conjunction for each of the 1,560 allocations. Thus a model is exactly a strictly positive profile with no target allocation. The domain and zero-limit arguments of the one-edge audit apply without change to a finite conjunction of two weak comparisons. Sorting row 1 entails only a common permutation of all goods, never a permutation of agent labels or of edge roles. All statements are invariant under independent positive row scaling.

In the run `ORDER_B=1 NORMALIZE=1 PAT=<pattern> python3 efx_six_good_two_directed_independent.py`:
- `doubleout`: `-1` (UNSAT), 5.555 s.
- `doublein`: `-1` (UNSAT), 4.651 s.
- `disjoint`: `-1` (UNSAT), 19.835 s.
- `chain`: `-1` (UNSAT), 7.585 s.
- `mutual`: `1` (SAT), 0.697 s.

Each generated formula contains 701,783 bytes of counted assertion/declaration text before line separators. Direct exact enumeration of the manuscript's separately stated integer mutual counterexample, with no solver, reproduced 68 EFX₀ assignments, 34 satisfying each direction, 0 satisfying both. One-edge sufficiency is audited in its separate note.

## Anchored lift

For each assigned distinct anchor q_i write R_i for agent i's six-good residual block. Fix an ordered comparison i→j; all values below are in row i. If the deletion removes q_j, the rival block becomes R_j. When it is nonempty, choose any g∈R_j; residual EFX₀ gives v(R_i)≥v(R_j−g) and q_i is worth at least g, so the full own bundle is worth at least R_j. When R_j is empty the desired inequality is nonnegative ≥0.

Next suppose the deletion removes g∈R_j. If the ordered pair is not an edge of the deficit graph, v(q_i)≥v(q_j); combine this with v(R_i)≥v(R_j−g). If it is an edge, the protected full residual comparison yields v(R_i)≥v(R_j), and v(g)≥m_i ≥ v(q_j)−v(q_i). Thus
v(R_i)+v(q_i) ≥ v(R_j−g)+v(g)+v(q_i) ≥ v(R_j−g)+v(q_j).
All deletions including zero-valued goods are included. A strict deficit with m_i=0 cannot pass the hypothesis. Zero or one graph edges are covered by the existing ordinary or single directed result (or by adding nonopposite constraints). Therefore the lifted theorem is valid for ≤2 nonopposite deficits, with no assumption on residual pair caps.

The three examples specialize correctly: 2+2 gives only B→A and D→C via distinct runners-up; 3+1 gives only B→A and C→A; 2+1+1 includes the previous one-edge case. “Dominates every good except favorite” is a rowwise weak inequality plus the explicit distinctness of assigned labels, not a claim that arbitrary runners-ups can always be chosen. The corollary is a strict conditional allocation theorem and has no claim to exhaust any favorite type.

## Exact orbit replay
```python
from itertools import combinations, permutations
from collections import Counter
verts=range(4)
edges=[(i,j) for i in verts for j in verts if i!=j]
def canon(pair):
    return min(tuple(sorted((p[u],p[v]) for u,v in pair))
               for p in permutations(verts))
representatives={
 'doubleout':((1,0),(1,2)), 'doublein':((1,0),(2,0)),
 'disjoint':((1,0),(2,3)), 'chain':((1,0),(0,2)),
 'mutual':((1,0),(0,1)),
}
counts=Counter(canon(q) for q in combinations(edges,2))
assert len(counts)==5 and sum(counts.values())==66
assert len({canon(q) for q in representatives.values()})==5
assert {n:counts[canon(q)] for n,q in representatives.items()}=={
 'doubleout':12,'doublein':12,'disjoint':12,'chain':24,'mutual':6}
print('PASS edge classes')
```
