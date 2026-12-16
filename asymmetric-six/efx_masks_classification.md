# Protected comparisons on six goods and fixed anchors on ten: complete graph classifications

Four agents, nonnegative additive values, all goods allocated, every deletion (including a zero-valued good). The following results concern **extra constraints**; none decides unrestricted ten-good EFX₀. Codes ij mean i → j. All graph inclusions below allow a permutation of agents and mean ordinary subgraph, not induced subgraph.

## Three universal properties

Fix a loopless directed graph E on the four agents. On six residual goods let mᵢ be agent i's minimum singleton value. In every case require ordinary EFX₀. The following are additional requirements, universally quantified over profiles, with the allocation chosen after seeing the profile:

- F(E): for every edge ij, agent i does not envy the full bundle of j: vᵢ(Pᵢ) ≥ vᵢ(Pⱼ).
- T(E): for every edge ij and every g ∈ Pⱼ, vᵢ(Pᵢ) ≥ vᵢ(Pⱼ ∖ {g}) + mᵢ. This only protects a trim plus the minimum; F implies T by additivity.
- A(E): on ten goods with four distinct designated anchors q₀,…,q₃ and six residual goods R, require that agent i receives qᵢ. Assume vᵢ(qᵢ) ≥ max_{g∈R} vᵢ(g) and vᵢ(qⱼ) − vᵢ(qᵢ) ≤ mᵢ on E, ≤ 0 off E. Require EFX₀ on the complete ten-good allocation, with no other restriction. One can equivalently require E to equal the exact set of strictly positive anchor deficits for purposes of this universal classification.

**Classification.**

| Property | Minimal forbidden directed subgraphs up to relabeling | Number of universal labeled graphs by edge count 0,1,2,3,4,5+ |
|---|---|---|
| F | 01,10 ; 01,02,12 ; 01,12,20 ; 01,02,13 ; 01,12,31 ; 01,02,31,32 ; 01,12,23,30 | 1,12,60,92,0,0 (165 total) |
| T and A | 01,10 ; 01,02,12 ; 01,12,20 ; 01,02,13,32 ; 01,12,23,30 | 1,12,60,128,18,0 (219 total) |

Thus T and A have the same universal graphs, though this alone does not assert pointwise equivalence for every profile. For A, the forbidden patterns are a reciprocal pair, either orientation type of a triangle, a three-step directed path with the forward endpoint shortcut, and a directed four-cycle. In particular, any oriented forest works. Both the diamond 01,02,13,23 and the directed complete bipartite graph 01,02,31,32 work for T and A, even though neither works for F.

For the sharp classification when the permitted deficit is a multiple of the minimum residual value, see [the threshold theorem](efx_masks_half.md).

For unequal caps, see [the weighted classification](efx_masks_weight.md) and [its matching corollary](efx_masks_two_excess.md).

## Proof

**Lifting.** T implies A. Give each i its residual bundle Pᵢ and anchor qᵢ. When checking envy of j after deletion of a residual good, the anchor difference is covered by the mᵢ bonus on E or by zero off E. When qⱼ is deleted, a nonempty Pⱼ loses no residual good, but vᵢ(qᵢ) covers any one of them; residual EFX₀ covers the remaining trim. For empty Pⱼ there is nothing to cover after deleting qⱼ.

**Positive cases.** Up to relabeling, the six F graphs and three extra T graphs in the trace table below suffice. F and T are downward closed and F(E) implies T(E). The independently enumerated coverage check in [the witness script](efx_masks_witness.py) verifies, for each of the 2¹² labeled directed graphs, exactly one of (a) being a subgraph of a positive representative or (b) containing a forbidden representative. This is checked separately for F and T, including the minimality of the forbidden graphs.

Here is the real-arithmetic reduction underlying each positive trace. If a counterexample exists on strictly positive residuals, no allocation with an empty block can be EFX₀: somebody else holds a pair or more. Conversely it suffices to find one valid nonempty partition. There are 65 unordered partitions, 45 with sizes 1,1,2,2 and 20 with sizes 1,1,1,3, giving 1,560 labeled allocations. Sort row 0 weakly descending by a common permutation of goods. For each allocation, at least one required inequality would be violated **strictly**. There are only finitely many strict violations and positive singleton values, so a single sufficiently large positive scaling makes all selected gaps and singleton values at least 1. For T set the extra variables bᵢ=mᵢ on the scaled profile. The formula only constrains 0 ≤ bᵢ ≤ xᵢg for every g, which still includes this choice; replacing bᵢ by the true minimum can only make a violation easier.

For each labeled allocation the assertion is a disjunction of failures, written with a unit gap, own value + 1 ≤ rival quantity. On a protected F edge the quantity is the full rival value (which dominates all trims), otherwise it is every possible rival trim plus bᵢ on protected T edges and zero elsewhere. For a singleton rival the trim test can be omitted: the recipient's nonempty bundle is worth at least mᵢ. Protected F singleton comparisons are retained. The proof traces refute these formulas. For nonnegative residual values perturb every entry by ε > 0. Take a constant-allocation subsequence as ε decreases to zero; inequalities are weak and the finite minimum is continuous, so every required inequality persists, including deletions of originally zero-valued goods. No perturbation of anchor relations is needed because we first establish T on the unperturbed residual profile and only then lift.

**Negative cases.** The [integer witness script](efx_masks_witness.py) supplies a matrix for each forbidden graph. It directly checks every one of 4⁶ residual assignments, including empty blocks, with integer arithmetic. For T witnesses it also constructs all four anchor columns in row i by
vᵢ(qⱼ)=max_{g∈R}vᵢ(g)+mᵢ·1[ij∈E].
The diagonal is the maximum and every residual minimum is positive. On these instances deleting a residual good in a rival's bundle forces exactly the corresponding T or ordinary trim inequality, since the anchor differences are exactly mᵢ or zero. Conversely lifting applies. Direct enumeration separately confirms no such anchored assignment is EFX₀. For a larger exact deficit graph, increasing any further off-diagonal anchor entry to that row's maximum plus its minimum cannot help the designated allocation; fixed anchors make these increases purely adverse. This proves necessity even for the exact-positive-deficit interpretation. These are **not** counterexamples to unrestricted EFX₀.

## Reproducibility and scope of checking

Use Python 3.11+ and libz3.so.4 (tested 4.13.3.0) to regenerate candidate JSON proof DAGs. The [exporter](efx_masks_export.py) is not trusted for deduction. The [checker](efx_masks_kernel.py) uses only the Python standard library and independently generates the assertions by assigning owners to goods, not by enumerating unordered partitions. It validates typed backward dependencies, input membership, exact rational Fourier–Motzkin theory lemmas, propositional resolution, equality and hypothesis discharge, and an unconditional false conclusion. It adapts the earlier one-edge kernel to 28 real variables, a different input generator, and an explicit rejection of congruence between distinct numeric or variable leaves. The T traces use 1,617 input assertions, the F traces 1,589. Alternative solver versions may produce unsupported or different proofs. A solver verdict, digest, or timeout alone never certifies a positive case. This is a computer-assisted result, not Lean formalization or external peer review.

Run in Bash from the source directory (the traces are regenerated, not bundled):

```bash
set -euo pipefail
python3 efx_masks_witness.py
for e in 10,20,30 01,02,31 01,02,30 01,12,23 01,12,32 10,12,13; do
  python3 efx_masks_export.py "$e" full | python3 efx_masks_kernel.py "$e" full
done
for e in 01,02,13,23 01,02,31,32 01,12,31; do
  python3 efx_masks_export.py "$e" trim | python3 efx_masks_kernel.py "$e" trim
done
```

To check a supplied JSON file without Z3, run `python3 efx_masks_kernel.py 01,12,31 trim < proof.json`, substituting the correct edge list and mode. The following SHA-256 values identify the particular uncompressed compact JSON traces including the final newline. The nine replays checked 1,662,593 proof steps across 1,966,669 total nodes.

| Mode | Graph | Nodes | Proof steps | SHA-256 |
|---|---|---:|---:|---|
| full | 10,20,30 | 369438 | 318503 | 4fe88d23032f51f608e728a6572413aca0a920ca9de3bae498b7f9f03a94b27d |
| full | 01,02,31 | 316373 | 271058 | 3653d39e24bfc476343fecf388d96241c7000afe4759b1cdb0e1e22855b10ef6 |
| full | 01,02,30 | 95837 | 76071 | 2551e6ea6193417e328f79fa7703a2c7d7354a80ef0d0e675122a08fda3c7756 |
| full | 01,12,23 | 361905 | 310400 | 7970dd0737662d3577e21ba735e524a6a14241ab8950a7a2a4ccc7b78aff4728 |
| full | 01,12,32 | 470055 | 409385 | 0b222f74ac120ce4aa582a7b9ca564d59fb7f5ac58ec048dc3d2dc4ffd71f84b |
| full | 10,12,13 | 121566 | 96244 | 9160f417098ee0544138e388c2bf49a639b461e81c32134e1930377b41afb203 |
| trim | 01,02,13,23 | 93894 | 74681 | 917ea6b2eb8402d3e73d1e928906bf1f92df063fa2e43a0d5d3c23e76cea7e6d |
| trim | 01,02,31,32 | 43187 | 31115 | 6d79e323a9a3d9b768586a4e504cd3f6c1a602b388c4c08f02e7b1a2d947c6ac |
| trim | 01,12,31 | 94414 | 75136 | 5797e7d1c8ac9e8d975b812d4dc5018cad00fddc6b5e1754e252d1e555a36cef |
