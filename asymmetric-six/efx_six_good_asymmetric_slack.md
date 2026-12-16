# Six goods, four agents: complete EFX₀ plus one directed no-envy condition

## Statement and scope

Fix four nonnegative additive rows on exactly six labelled goods, and any ordered pair of distinct rows B,A. There is a complete EFX₀ allocation P in which v_B(P_B)≥v_B(P_A). In particular P also satisfies v_B(P_B)−ρ_B(P_A)≥min_g v_B(g) when v_B has positive minimum; for zero minimum, the latter is ordinary EFX₀. Here ρ(B) is the maximum value after any one deletion, and ρ(∅)=0. The result asserts a directed condition for just one selected pair; it does not impose mutual envy-freeness, simultaneous conditions toward other rows, or prescribe which row must take a singleton. Status: exact QF_LRA check by libz3 4.13, independently audited with two exact encodings. This is a solver-trusted result, not a solver-independent proof certificate or a claim about unrestricted ten goods.

## Finite exact reduction

Permute rows so A and B are rows 0 and 1, respectively. Relabel the six goods so B's six entries are weakly increasing. This preserves all conditions and exhausts ties without choosing one privileged physical label. We may decide existence for strictly positive rows, independently normalized to have total 1. For a profile with zero entries, add a common ε>0 to all entries (or row-by-row), normalize if desired, and use row scaling invariance to obtain witnesses before normalization. Along a sequence of ε→0 some of the finitely many allocations recurs infinitely often. Its inequalities are weak and affine in the valuations, hence pass to the limiting original profile, including a completely zero row. (No claim about fixed-profile genericity is needed.)

At strictly positive valuations every complete EFX₀ allocation has nonempty blocks: there would otherwise be at most three nonempty blocks with six goods total, in particular some positive trim, contradicted by the empty recipient. Therefore only the 1,560 surjections from six labels to four rows need be considered, count 4^6−4·3^6+6·2^6−4. Their possible sizes are 1+1+2+2 and 1+1+1+3. We generate the surjections directly from all 4^6 words and assert the count.

For a fixed allocation P=(P_0,...,P_3), the negation of “EFX₀ and directed no-envy B→A” is exactly the disjunction of these literals:
* For each row i, each rival j≠i, and each g∈P_j with |P_j|≥2, v_i(P_i)<v_i(P_j−g).
* v_B(P_B)<v_B(P_A).

A singleton rival's only trim is the empty set, so its deletion inequality is automatic and omitted. Do not omit comparisons based on the value of the deleted item. Every v_i(S) is the sum of its declared real singleton variables. To refute universal existence, require every one of the 1,560 clauses, all entries positive, every row sum 1, and B's weak ascending order. This formula is UNSAT: see `efx_six_good_asymmetric_smt.py`, `MODE=noenvy python3 efx_six_good_asymmetric_smt.py` prints result -1. In an independent same-script run, replacing the last disjunct by failure of the min-slack inequality also gives UNSAT. The direct min-slack run is redundant once the stronger directed formula is audited, but it checks that no spurious directed-to-quantitative step is used.

For the analytical implication, if P_A is nonempty then v_B(P_A)=ρ_B(P_A)+min_{a∈P_A}v_B(a), and the latter minimum is ≥min over all labels. All positive witnesses above have P_A nonempty and P_B nonempty. For zero entries in the final profile one can pass the min-slack inequality by continuity as well, so there is no empty-block issue. The encodings and UNSAT runs have been independently replayed; the underlying SMT solver is trusted for UNSAT. The exact parameterized sharpness family and the false prescribed-singleton rule are recorded separately at `efx_six_good_asymmetric_sharpness.md`.

## Consequence: a weak near-runner-up class for four agents and ten goods

Let A,B have favorite x, C favorite y, D favorite z, x,y,z distinct. Assume there is a distinct residual label p whose value to B is weakly largest among goods other than x, and define the remaining six goods R=M−{x,p,y,z}. Suppose
```
v_B(x)−v_B(p) ≤ min_{g∈R} v_B(g).
```
Choose the six-good residual EFX₀ allocation above with B not envying A. Append x,p,y,z to A,B,C,D respectively. A,C,D append true favorite goods, so all their EFX₀ comparisons follow from the paired residual proof. For B, dropping any rival's anchor is covered by residual EFX₀ followed by v_B(p)≥v_B(g) for any residual g; if the rival residual is empty the trim is empty. If a deletion retains y or z, use the residual inequality and p≥y,z in B's row. If a deletion retains x, the corresponding residual trim of A is covered with the entire premium Δ by the min-slack property. Thus the full allocation is EFX₀ and respects the designated holdings. This strengthens the exact favorite tie case. At vanishing minimum the premise forces a tie Δ=0. The scope is deliberately not the unqualified 2+1+1 favorite pattern.

A second libz3 run with allocation assumptions produced a core of 550 out of 1,560 candidate allocations. The sorted 1-based indices in lexicographic surjection order are in `efx_six_good_directed_unsat_core.txt`. The same theorem formula with all domain constraints and only these 550 clauses was replayed directly and also returned -1. Replay with `MODE=noenvy CORE="$(cat efx_six_good_directed_unsat_core.txt)" python3 efx_six_good_asymmetric_smt.py`. This *core* is not a solver-independent proof. Proof objects from the stock libz3 proof mode were not replayed: solving succeeded, but converting the proof AST to text took far longer than solving; the formatting process was stopped. The trusted standalone evidence remains explicit, short QF_LRA generation plus UNSAT by Z3 4.13.3.0. No external solver or certificate proof checker was available in this run.
