# A sharp half-minimum threshold for four fixed anchors

There are four agents with nonnegative additive values. Every good is assigned. EFX₀ requires that each agent weakly prefers their own bundle to any rival bundle after **any** single deletion, even deletion of a good worth zero. This result classifies extra guarantees, not unrestricted ten-good EFX₀.

## Statement

Let E be a loopless directed graph on the agents, α ≥ 0 a real number, and mᵢ the least singleton value in row i on six residual goods R. Consider these universal properties (one allocation must work for all comparisons, chosen separately for each profile):

* **Tα(E):** On R there is an EFX₀ allocation P such that, whenever ij ∈ E and g ∈ Pⱼ, we have vᵢ(Pᵢ) ≥ vᵢ(Pⱼ ∖ {g}) + α mᵢ.
* **Aα(E):** On R plus four designated anchors q₀,…,q₃, require vᵢ(qᵢ) ≥ max over g ∈ R of vᵢ(g), and vᵢ(qⱼ) − vᵢ(qᵢ) ≤ α mᵢ on E and ≤ 0 off E. Every such instance has a complete EFX₀ allocation giving qᵢ to i.

**Theorem.** Tα and Aα have exactly the following universal graphs. Subgraphs need not be induced; ij denotes i → j. Counts are labeled.

| Range | Universal graphs | Count |
|---|---|---:|
| α = 0 | all | 4,096 |
| 0 < α ≤ 1/2 | directed acyclic graphs | 543 |
| 1/2 < α ≤ 1 | acyclic, containing neither 01,02,12 nor 01,02,13,32 up to relabeling | 219 |
| α > 1 | only the empty graph | 1 |

Equivalently, the 219 graphs are **transitively reduced DAGs**: no arc has an alternative directed path with the same endpoints. Such a path on four vertices can only have length 2 or 3, exactly the two excluded shortcuts.

For α > 0 the same classification for Aα holds if E must be the **exact** positive deficit graph. At α = 0 only the empty exact deficit graph is possible, so the table uses allowed arcs.

## Proof

**Transfer.** Tα implies Aα: add the prescribed anchors. After deletion of a residual good the relevant anchor difference is covered by the bonus on E and by ordinary EFX₀ off E. After deletion of qⱼ, the observer's own anchor covers any one residual good in Pⱼ and ordinary EFX₀ covers the rest (automatic if Pⱼ is empty). Conversely, given a residual profile, set the observer's own anchor and all non-edge anchors to the row maximum on R; on outgoing edges add α mᵢ. Deleting each rival residual good now forces exactly the Tα inequalities or the ordinary trims. Thus Aα implies Tα for allowed arcs.

**Sufficiency at 1/2.** Every acyclic graph is a subgraph of a relabeling of the transitive tournament 01,02,03,12,13,23. A single checked real-arithmetic refutation establishes T₁/₂ for this tournament. As in the unit-coefficient classification, any counterexample on strictly positive rows can be sorted by row 0 and scaled to make every singleton and one selected strict shortfall per assignment at least 1. Empty residual blocks cannot work at strictly positive values. For each of the 1,560 surjections, assert the disjunction of all failures

    vᵢ(Pᵢ) + 1 ≤ vᵢ(Pⱼ ∖ {g}) + bᵢ · 1[ij ∈ E].

Here 0 ≤ 2 bᵢ ≤ vᵢ(h) for every residual h; choosing bᵢ = mᵢ/2 is allowed. Singleton rival tests are automatic because own bundles are nonempty and bᵢ ≤ mᵢ. The rational replay below refutes the simultaneous assertions. For nonnegative profiles perturb every residual entry by ε > 0 and take a subsequence with constant allocation as ε decreases to zero. All inequalities, including the minimum, are continuous and weak, so the limit also covers zero goods. This proves the case α = 0 as well, since ordinary EFX₀ is all that is required there. For 1/2 < α ≤ 1 the 219 positive cases follow from the unit-coefficient classification by monotonicity. An empty graph imposes only ordinary EFX₀ for every α.

**Necessity, for real coefficients rather than a grid.** The [integer endpoint checker](efx_masks_half_witness.py) gives matrices X,Y, a common positive row minimum M and two absolute deficits d,D. Use the profile (1−t)X+tY, 0 < t ≤ 1, and bonus (1−t)d+tD = α M. Each row has a common minimizing good at both endpoints, so its minimum stays M.

| Forbidden subgraph | d/M | D/M |
|---|---:|---:|
| two-, three- or four-cycle | 0 | 1 |
| transitive triangle or three-step directed path with its forward shortcut | 1/2 | 1 |
| one arc | 1 | 2 |

For every one of the 4,096 assignments, including empty blocks, the checker finds the **same** i,j,g at both endpoints (it may depend on the assignment), with g ∈ Pⱼ, for which the rival trim plus the marked bonus minus the own value is ≥ 0 on the left and ≥ 1 on the right. This difference is affine, hence at least t > 0 throughout the indicated half-open interval. No failure is inferred at the excluded left endpoint. Adding edges can only worsen these failures, and all residual minima are positive, so the transfer construction gives the exact positive deficit graph as well. For α > 2 keep the right endpoint profile and increase the coefficient. The checker also enumerates graph coverage; the 543 acyclic graphs by edge count are 1,12,60,152,186,108,24. The remaining classification follows because any directed cycle contains a simple cycle of length 2, 3 or 4.

## Corollary: a sharp threshold when the final anchor matching must remain eligible

Fix four candidate anchors Q. Let an agent call q eligible if it is worth at least their largest residual singleton and is within α mᵢ of their best anchor in Q. For 0 ≤ α ≤ 1/2, if a perfect matching using eligible anchors exists, then there is a complete EFX₀ allocation with one **eligible** anchor per agent. Choose an eligible matching maximizing the sum of own anchor values. Its positive deficit graph is acyclic, since rotating along a directed cycle would strictly improve every participant and preserve eligibility. Apply the theorem.

The constant 1/2 is sharp for this formulation. For any α > 1/2 use the transitive-triangle obstruction at β = min(α,1) and its parameter t > 0. Set each own anchor to the row maximum on R and each marked rival anchor to that maximum plus β M. Set every unmarked rival anchor to the maximum **minus** η, where 0 < η < t. All anchor values are nonnegative. The matching of own anchors is eligible, and it is the only eligible matching: all unmarked rivals fall below the residual maximum, while the marked edges contain no directed cycle. Each certified residual-deletion failure for the prescribed matching remains strict, since the loss of margin is at most η < t. This does **not** rule out an EFX₀ allocation that uses an ineligible anchor or changes how the anchors are distributed.

## Reproduction

Use Python 3.11+ and libz3.so.4 (tested 4.13.3.0) for generation; only the Python standard library is needed for replay of supplied JSON and for the endpoint checker. The unit-coefficient proof traces are separate. From this directory:

```bash
set -euo pipefail
python3 efx_masks_half_witness.py
python3 efx_masks_export.py 01,02,03,12,13,23 half | python3 efx_masks_kernel.py 01,02,03,12,13,23 half
```

The half-mode certificate checked 82,637 DAG nodes and 64,816 proof steps. SHA-256 of the uncompressed compact JSON including its final newline: `5ecf679b178ee535da4b51fac48b6f21448e1912543b631ac484b8b79e23915a`. The checker regenerates the domain and all assignment clauses independently of the generator. As before, a solver verdict or hash alone is not the proof. This is a computer-assisted proof, not a Lean formalization.
