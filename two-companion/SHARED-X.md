# Shared-X small pairs: companion-free strengthening


## Theorem

Four agents with nonnegative additive valuations share ten indivisible goods. Distinct labels x and y are favorite singleton goods for the three agents in X and the remaining agent D, respectively. Other ties are permitted. Let N be the eight residual goods and let H_i be agent i's favorite singleton value.

A residual charge is a subset S of N for which v_i(S) > H_i for some agent i. Its supporters are all such agents. A minimal charge is inclusion-minimal among charges across **all** agents. A small pair consists of disjoint minimal charges whose union has at most seven goods.

Assume:

1. Every two distinct goods in N together are worth at most H_i to each i.
2. For every small pair (E,F), every supporter of E equals every supporter of F. Equivalently, the two nonempty supporter sets are the same singleton. This condition does not constrain disjoint minimal charges covering all eight residual goods.
3. At least one small pair has its common supporter r in X.

Then a complete EFX₀ allocation exists with x a singleton. No lower bound involving y and one or two companions is needed. In particular, y may be worthless to every agent in X. This is a conditional four-agent, ten-good result; it makes no claim about unrestricted EFX.

## Proof

Divide a nonzero row by its favorite to normalize H_i = 1. Replace any identically zero row by unit value on its designated favorite, zero elsewhere. This changes no residual charges, introduces no pair-cap failure, and restoring an indifferent row cannot invalidate EFX₀. Write i(S) for a normalized value. A trim deletes any one good of a nonempty bundle, including a zero-valued good. To verify EFX₀, every agent's own value must cover every trim of every other bundle in that agent's row.

**Constrained cut.** Fix r from assumption 3. Among ordered cuts W,V of N such that each side contains a globally minimal charge supported by r, first maximize min(r(W),r(V)), then maximize the minimum cardinality of a side attaining that minimum value. The feasible set is nonempty by assumption 3; both side values exceed 1.

In this cut r(V) ≥ r(W minus p) for every p in W, and symmetrically. Indeed, if r(W minus p) > r(V), the offending trim contains a globally minimal charge T. A globally minimal charge on V supported by r is disjoint from T and together they omit p, so assumption 2 forces T to have exactly supporter r. Moving p from W to V is therefore feasible. The old minimum side was uniquely V; now the minimum value either rises, or is still uniquely on V enlarged by p, contradicting the tie break. This argument admits zero-valued moves and tied favorites.

**Caps.** A charge has at least three goods by assumption 1, so the cut sizes are 4+4 or 5+3. Every triple in a cut side of size at least four is worth at most 1 to each agent other than r. Otherwise that triple would itself be globally minimal by the pair cap and, with a minimal r-charge on the opposite side of size at most four, form a small pair with different supporters. Consequently all cut trims in non-r rows are bounded by 1 except possibly four-good trims of the five-good side.

**Case I: no offending non-r trim.** Give x and y as singletons to one agent in X other than r and to D, respectively. Both reach 1, and all confronting trims are bounded by 1 or empty. The remaining X agent chooses a favorite of W,V; give the other side to r. The chooser covers the other side in full by nonnegativity and preference. The cut inequalities cover r's comparisons. Both residual owners face only empty trims from x and y.

**Case II: an offending non-r trim.** Necessarily W has five goods (renaming as needed), V has three, and for some p in W the four-good Q = W minus p satisfies s(Q) > 1 for some s other than r. Put P = {y,p}. The set V is itself a globally minimal charge, since it contains a charge and all proper subsets are capped. Take a globally minimal charge T inside Q. It and V are disjoint and omit p, so both have r as their only supporter. In particular r(Q) ≥ r(T) > 1, even if Q itself is not minimal.

The following comparisons suffice for every remaining allocation:

- Every row other than r values all Q trims at most 1 by the triple bound on W. All V trims are pairs and all P trims are singletons, so these trims are capped at 1 in every row.
- If r receives V, then r(V) ≥ r(Q) by the cut. This covers all Q trims, and r(V) > 1 covers P trims. If r receives Q, then r(Q) > 1 covers all V and P trims.
- Whoever in X gets x reaches 1 and is not r, hence covers every other trim. The only trim anyone sees from x is empty.

If an offending s is in X, give r:V, s:Q, D:P and the remaining X agent x. Agent s reaches strictly above 1 and sees just V and P trims and the empty trim. Agent D reaches at least 1 via y in P and covers all Q and V trims. These and the common comparisons establish EFX₀ without any companion inequality.

Otherwise D(Q) > 1. Give one agent in X other than r the singleton x. Let the remaining agent b in X other than r choose a favorite among V,Q,P; take any tie break.

| Choice of b | r receives | D receives |
| --- | --- | --- |
| V | Q | P |
| Q | V | P |
| P | V | Q |

Agent b covers both opposing menu blocks in full and faces the empty trim of x. Agent D receives Q or P, each worth at least 1 to D, so D covers all opposing trims by the bounds above. The stated comparisons for r and the x owner apply in every line. The four bundles partition all ten goods, and this exhausts the cases. ∎

## Scope and audit notes

The original shared-X proof's fallback A(P) < ρ_A(Q) in the r ≠ A, only D high subcase cannot actually occur under its assumptions: A(Q) ≤ 1, so its own companion inequality covers Q trims. This redundancy is not a proof error. The strengthened proof instead drops that condition completely, treating the two X agents other than r symmetrically. The proof never treats D as a member of X, never uses the result when the only shared supporter is D, and never infers that the unrestricted 4×10 problem is solved.