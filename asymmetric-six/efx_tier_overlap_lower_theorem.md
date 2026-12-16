# Middle overlap two or three in the lower three-tier cone

Four agents share ten goods. Two known agents have the same top label x, but their middle sets of four labels intersect in exactly two or exactly three. The remaining labels have each row's low value. Independently for each known row, assume
    2ℓ≤m≤3ℓ,
    max(m+ℓ,2m−2ℓ) ≤ h ≤ min(m+2ℓ,2m−ℓ).
One other agent (the cutter) has arbitrary nonnegative additive values. The fourth (the chooser) may have arbitrary normalized monotone preferences. There exists complete EFX₀, with every deletion checked, including goods of zero value. This theorem does not require the known rows to be multiples of one another. It does not cover the upper cone, differing overlap sizes, or unrestricted EFX.

## Prepared plans that work throughout the cone

Use the one-secretive closure method and rank refutation from the separate fixed 5:3:1 theorem. Here labels may be taken x=0, first middle set {1,2,3,4}, and second middle set {1,2,5,6} when k=2 or {1,2,3,5} when k=3. Begin with the 9:6:2 template on each respective tier arrangement. For a four-block partition each known row's eligible blocks are those for which its own value covers every rival trim. Require eligibility not only at the 9:6:2 template but also at all three normalized lower-cone corners (h,m,ℓ)=(3,2,1),(4,3,1),(5,3,1), in that row's label classes. This robust intersection is justified exactly: every literal trim comparison is linear in the row's tier values; each actual positive-ℓ row is a scaled convex combination of the three corners; if ℓ=0 then it is identically zero. It is essential to filter for corner robustness before proceeding. Although the 9:6:2 template alone gives 3,732 or 3,842 prepared plans respectively, some additional plans containing a size-5 block have no uniform corner check; only 3,684 or 3,776 remain here. Both the known-row eligibility and the transfer of the 2×2 Hall matching are independently checked by literal deletions.

A plan designates one block for the cutter, offering any of the other three to the chooser. It is prepared when for every possible offer the two remaining blocks can be EFX-matched to the known agents with respect to all four blocks. A prepared plan is active if the cutter accepts its designated block by EFX₀. It requires the one-good trims of that block; it supplies all required trim-subsets contained in one of its three offers. A nonempty set of active plans in which every requirement is supplied somewhere in the set gives a solution: offer every offer in the set, let the chooser select a favorite, then implement any plan that lists the chosen block itself among its three full offers, with the EFX matching for the two known owners. Monotonicity protects the chooser against cutter trims by closure and against known-agent trims by domination by available offers. The method does not query the chooser beyond choosing a favorite.

## Exact rank contradiction

If all active plans are pruned by repeatedly discarding those requiring an unsupplied trim, give each trim the first round t when it is unsupported among plans still alive after t rounds. For a plan removed in round t→t+1, its failed requirement has rank ≤t, while each trim it supplied has rank ≥t+1. Conversely such ranks rule out a closed active collection (choose a minimum-ranked supplied trim in one). Thus a counterexample satisfies the exact linear disjunctions (cutter fails a deletion by a unit gap, or a missing trim has a smaller rank than every supplied trim). The cutter's first common-type ordering is sorted within all tiers that agree for both known rows by relabeling; if strictly positive, apply a common positive scaling to get positive singletons and selected strict violations at least 1. If zeros remain in the actual cutter row, perturb it by ε and extract one repeated closed menu; known-row eligibilities and fixed requirements are unchanged, and all cutter inequalities are weak. This gives exact EFX₀ at the limit. The proof kernel independently regenerates these formula and plan counts, and checks all exact matching transfers.

Run Bash with `set -o pipefail`:
```bash
for k in 2 3; do
  python3 efx_tier_overlap_lower_export.py "$k" | python3 efx_tier_overlap_lower_kernel.py "$k"
done
```
Libz3 4.13.3.0 produces the candidate trace (generic solver for k=2, QF_LRA selector for k=3); only Python's standard library is needed to check a supplied trace. The exporter is untrusted.

| Middle overlap | Robust plans | Trim-subset universe | Distinct assertions | Trace bytes | SHA-256 (JSON with terminal LF) |
|---:|---:|---:|---:|---:|---|
| 2 | 3,684 | 81 | 3,699 | 6,178,976 | `b3bd110c1f4e56d0f271e9e7ab5452e7dda05b6aff31efeae016ab7c6e9717b6` |
| 3 | 3,776 | 72 | 3,216 | 3,376,114 | `d274cc2274bdae5289734ccad5308ae6bdf8b071afc2936eda092671350e4f3c` |

Overlap 3 exact replay passed all 92,376 DAG nodes and 55,521 proof steps. A second solver constructor exported a different trace that also passed (104,014 nodes, 59,262 steps, SHA-256 `b2ddec625ca0beeb2d64fbc823a26cc16609092945634375b6bfc5c7982eba39`). Overlap 2 exact replay passed all 165,414 DAG nodes and 95,558 proof steps. The kernel removes immediate OR arms only when complemented by proved units, then may weaken the residual or check the claimed consequent by exact entailment for each surviving immediate arm. No Lean formalization or external review claimed.
