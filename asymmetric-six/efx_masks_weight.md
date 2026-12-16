# Exact characterization with a different deficit on every edge

Four agents have nonnegative additive values. All goods are allocated, and EFX₀ tests every deletion, including zero-valued goods. This theorem concerns **universal guarantees with prescribed anchors or additional margins**, not unrestricted EFX₀ on ten goods.

## The condition

Fix any nonnegative real numbers βᵢⱼ for the twelve ordered pairs of distinct agents. Put an arc i → j in E precisely when βᵢⱼ > 0. On six residual goods R let mᵢ = min over g ∈ R of vᵢ(g). The following are equivalent:

1. Every residual profile admits an allocation P satisfying, for each i ≠ j and g ∈ Pⱼ,

       vᵢ(Pᵢ) ≥ vᵢ(Pⱼ ∖ {g}) + βᵢⱼ mᵢ.

2. For four additional distinct designated anchors q₀,…,q₃, every ten-good instance satisfying the two bounds below admits a complete EFX₀ allocation giving qᵢ to i:

       vᵢ(qᵢ) ≥ max over g ∈ R of vᵢ(g),
       vᵢ(qⱼ) − vᵢ(qᵢ) ≤ βᵢⱼ mᵢ.

3. The following three tests pass:

   * E is acyclic.
   * Every βᵢⱼ ≤ 1.
   * **Comparable targets share a budget:** for distinct i,j,k, if j reaches k along positive arcs, then βᵢⱼ + βᵢₖ ≤ 1.

For example, with only 01, 02 and 12 positive, the additional inequality is β₀₁ + β₀₂ ≤ 1 regardless of how small β₁₂ is. If β₁₂ becomes zero, that inequality disappears. No analogous sum bound is imposed on two incomparable targets. The half-minimum and unit-minimum graph classifications follow by taking all positive weights equal.

The condition is necessary for *every* profile to work. A particular profile may work even if the tests fail. The result does not assert uniqueness of an allocation or that a failure persists after allowing reassignment of the anchors.

## Proof

**Transfer.** Add each designated anchor to its residual bundle. When a rival residual is deleted, the margin covers the permitted anchor deficit. When a rival anchor is deleted, the observer's own anchor can cover one rival residual, and ordinary residual EFX₀ covers the remainder. Empty rival residuals cause no problem. Conversely, choose the own anchor at the row maximum on R and each rival anchor at that maximum plus βᵢⱼ mᵢ. Every residual deletion then forces exactly inequality 1. All lower examples below have positive minima, so the same universal classification holds if E is required to be the exact positive anchor deficit graph.

**Sufficiency.** A template F is a transitively closed subgraph of the natural order 0 < 1 < 2 < 3. On its arcs allow independent real bonuses bᵢⱼ ≥ 0, each bounded by every residual singleton value in row i. Whenever ij and jk belong to F, additionally bound bᵢⱼ + bᵢₖ by every residual singleton value in row i. Set bonuses off F to zero.

The [coverage check](efx_masks_weight_witness.py) enumerates all 4,096 directed graphs, retains the 543 acyclic ones, and verifies that each embeds into a relabeling of one of the five templates in the table below with this property: if two outgoing E-arcs ij and ik have targets ordered j → k in F, then j already reaches k in E. Thus bᵢⱼ = βᵢⱼ mᵢ obeys all template constraints. Any extra pair constraint where an arc has zero bonus is automatic.

The five template refutations concern **all bonuses simultaneously as variables in the counterexample search**, not one sample of coefficients. On strictly positive residuals, empty blocks cannot satisfy ordinary EFX₀. On the 1,560 nonempty labeled allocations, a counterexample must strictly violate some comparison on each allocation. A common scaling makes all singletons and one selected violation per allocation at least 1, scaling the bonuses too. A common permutation sorts row 0. For each allocation assert the disjunction of failures

    vᵢ(Pᵢ) + 1 ≤ vᵢ(Pⱼ ∖ {g}) + bᵢⱼ.

A singleton rival can be skipped because the bonus never exceeds the value of a nonempty own bundle. The rational replay below refutes this system for each template. For zeros, add ε > 0 to every residual entry with β fixed and pass to a constant-allocation subsequence as ε decreases to zero. Every comparison in 1 is continuous and weak. This step does not perturb the anchors.

**Necessity of acyclicity and individual caps.** The [uniform endpoint witnesses](efx_masks_half_witness.py) apply to every positive cycle: choose the smaller of 1 and the least coefficient on the cycle, and use the corresponding two-, three- or four-cycle obstruction. For a coefficient above 1 use the one-arc obstruction at the smaller of that coefficient and 2. Increasing any bonuses afterward cannot repair a strict failure.

**Necessity of the shared budget.** Assume the first two tests pass. If the third fails, both offending outgoing arcs have positive weights. Relabel so that their source is 0, their targets 1 and 2, with 1 reaching 2, and write A = β₀₁, B = β₀₂. A path from 1 to 2 cannot visit 0 in a DAG. Thus the offending pattern H is either 01,02,12 or 01,02,13,32. In either case A + B > 1.

The [three-vertex witness check](efx_masks_weight_witness.py) supplies three matrices X,Y,Z per pattern, all with minimum 4 in every row at a common minimizing column for that row. Associate unit coefficients on 01 only with X, on 02 only with Y, and on every arc of H with Z, zero elsewhere. For each of the 4,096 assignments including empty blocks, the checker finds the **same** triple i,j,g for all three vertices, possibly different between assignments. The right-hand side of 1 minus its left-hand side is ≥ 0 at X and Y, and ≥ 1 at Z.

Take t to be the minimum of A + B − 1 and all positive coefficients along the path from 1 to 2. Mix X,Y,Z with weights 1 − B, B − t, t. These are nonnegative, sum to one and t > 0. The mixture keeps all minima at 4. The mixed coefficients on 01 and 02 are 1 − B + t ≤ A and B; on each path edge the coefficient is t; on all remaining edges it is zero. Every assignment has a violation of at least t by affinity, and increasing to the prescribed coefficients preserves it. This proves necessity over the whole real parameter domain.

## Reproduction

From this directory, with Python 3.11+ and libz3.so.4 (tested 4.13.3.0) for generating candidate traces:

```bash
set -euo pipefail
python3 efx_masks_half_witness.py
python3 efx_masks_weight_witness.py
for e in 01,02,03 01,02,03,12 01,02,03,12,13 01,02,03,13,23 01,02,03,12,13,23; do
  python3 efx_masks_export.py "$e" weighted | python3 efx_masks_kernel.py "$e" weighted
done
```

The integer witnesses and the rational replay checker for a supplied JSON trace use only the Python standard library. The weighted mode uses 24 residual values and six possible edge variables indexed by 01,02,03,12,13,23. Each row below refers to the uncompressed compact JSON including its final newline; generation is not trusted for deduction. Total: 522,567 nodes and 417,335 checked proof steps. A solver verdict or hash alone is not the proof.

| Template | Nodes | Proof steps | SHA-256 |
|---|---:|---:|---|
| 01,02,03 | 70729 | 55430 | `35732995140d364d0999331636a7849df6f9138b01007c567b867ef9e1f5b0d0` |
| 01,02,03,12 | 105941 | 85072 | `64e2c7a21f8cd6370cfa32e3d61a4baf1db243ff129a8e548ce1c4bdd0cdad24` |
| 01,02,03,12,13 | 89647 | 69987 | `bebd65a2b87cfe6607eea1e0f4a5092e2d39fa9efaefceeda7532292523043fa` |
| 01,02,03,13,23 | 118669 | 95830 | `94ad50acc28d190ff0abc7dadef999e8ac16ec5bcb541a1a4e8bea033902650e` |
| 01,02,03,12,13,23 | 137581 | 111016 | `7226e6b7287fb5841c45a6092539e3a6e2824c752852ad2949e415340fc16b0d` |
