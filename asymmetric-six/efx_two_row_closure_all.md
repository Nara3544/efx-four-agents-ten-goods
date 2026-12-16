# Two fixed 5/3/1 rows with distinct middle tiers: one-secretive EFX₀

**Claim.** Give four agents ten indivisible goods. Two known agents value the same good x at 5 each. Each values exactly four of the other goods at 3 and the other five at 1; their size-four middle tiers are **different** (intersection size k from 0 to 3). Positive scaling of either of these two rows is harmless. A third agent, called the cutter, has arbitrary nonnegative additive values. The fourth agent, the chooser, can have arbitrary normalized monotone preferences and need only select its favorite offered block. Then there is a complete EFX₀ allocation. The result does not imply the unrestricted conjecture.

## The menu reduction

A plan comprises a partition P into four nonempty blocks and a designated block B for the cutter. Its offers are the other three blocks. Call the plan *prepared* if for each possible chooser offer U the known agents can EFX-match to the two remaining blocks (with respect to all four original blocks). For a known row, define its threshold as the largest value of any block after one deletion. A block is eligible for that row exactly when its value is at least the threshold; including its own trim is harmless. After B,U are reserved, the 2×2 Hall test is that each eligible neighborhood is nonempty and their union comprises both remaining blocks. Label x=0 and the middle tiers {1,2,3,4} and {1,…,k} ∪ {5,…,8−k}. The plan census is given below.

A prepared plan is *active* at a cutter row if the cutter is EFX on B. For each plan p let D(p) be the collection of all one-good trims of B. Let F(p) be the collection of all trims in the universe of D(p) values (over the prepared plans) that are subsets of at least one offer in p. The trim universe is finite (47–82 subsets). A collection S of active plans is *closed* if for each p in S every member of D(p) is a member of F(q) for at least one q in S.

Any nonempty closed S solves the chamber. Offer every non-cutter block in every plan in S. The chooser chooses the offer of maximum value in this combined menu; pick any plan supplying it, give the cutter that plan's designated block, and let the known agents take the promised matching. The chooser is protected against the two known blocks because they are also offers in that plan, and against every trim of the cutter block by closure and monotonicity. Other observers are protected by preparation and activity. This requires only the chooser's favorite offer, not knowledge of its utility row.

## Failure certificate and finite reduction

There is no nonempty closed collection of active plans iff real ranks r(T) can be assigned to the 47 trims with this condition: for every active plan p there is T in D(p) such that r(T)<r(U) for **every** U in F(p).

- If the largest closed collection is empty, at stage 0 mark trims with no active supplier, then remove all currently active plans needing a marked trim; continue marking newly unsupported trims and removing their dependent plans. Every original active plan is eventually deleted. Assign each trim the step when it first loses all suppliers; a trim needed at removal of p is marked strictly before any trim p itself supplies.
- Conversely assume such ranks and a nonempty closed S. Since each plan supplies the empty trim (the universe includes that trim), the union of supplied trims is nonempty. Choose a smallest-ranked supplied trim and one supplier p in S. Its required lower-ranked trim must itself be supplied within S, a contradiction.

The encoding uses the cutter row x_g≥1 and ordinal cuts: sort the cutter row separately within each known-row column type (permuting such goods fixes both known rows). In overlap 0 only, exchange the two known agents and their tiers if needed to ensure x_1≥x_5. For each prepared plan assert that either the cutter's own block fails some EFX test by at least 1, or some required trim has rank less than every trim supplied by that plan. For failure on a positive row, choose one strict failed comparison for each cutter-ineligible plan; the finitely many positive entries and chosen gaps can be scaled simultaneously to ≥1. Thus failure gives a satisfying QF_LRA instance. Showing UNSAT proves the claim for positive cutter rows. With zeros, add ε to the cutter values only and take a subsequence with constant nonempty closed menu as ε→0. Preparation, requirements and support do not depend on the cutter row; all cutter comparisons are weak and continuous. The finite menu limit therefore handles all zero entries.

## Verification

Run Bash:
```bash
set -euo pipefail
for k in 0 1 2 3; do
  python3 efx_two_row_closure_all_export.py "$k" | python3 efx_two_row_closure_all_kernel.py "$k"
done
```

The generator needs Python 3.11+ and libz3.so.4 (tested 4.13.3.0) and need not be trusted. The standard-library checker reconstructs the input assertions with a separate enumeration of owner words and checks each preparation condition by literal four-block deletions. The trusted logic uses types, exact arithmetic and an unconditional contradiction. A general-purpose definitional-axiom label in the trace is accepted only if the formula is proved outright by exact real-linear entailment; the label itself is not trusted. No external peer review or Lean formalization claimed.

The overlap-zero proof replay checked 46,812 DAG nodes and 21,725 exact inferences. The uncompressed compact JSON (including its final LF) has SHA-256 `edf0cfb59d3d31bb0b46f37b89b5aeedebb77c4f35a8902088b82428d781ae3c`. Nested disjunction flattening is handled semantically: unit resolution removes the intersection of its premise alternatives with all established negative alternatives, permitting redundant negatives and checking weakening by set inclusion. Hypothesis discharge may entail the target by the exact linear arithmetic fallback. Bounded memoization and lazy normal forms keep the largest case manageable; its overlap-2 replay took about six minutes including generation. No inference is accepted from the mere Z3 rule name.

## Census and hashes

| Overlap k | Prepared plans | Distinct trims | Distinct regenerated input formulas | DAG nodes | Checked inferences | Compact JSON SHA-256 |
|---:|---:|---:|---:|---:|---:|---|
| 0 | 5664 | 47 | 5681 | 46812 | 21725 | edf0cfb59d3d31bb0b46f37b89b5aeedebb77c4f35a8902088b82428d781ae3c |
| 1 | 5694 | 73 | 5709 | 149428 | 87260 | 2cff246da274e4467468df07471392c9c5d69ac9cded8e4ecfa44e6f403a6cbf |
| 2 | 5676 | 81 | 5647 | 185315 | 107783 | 7a118d336e2d186f760bc27627d94404ad37633e58dddc48249ce25b96a4fa87 |
| 3 | 5524 | 82 | 5406 | 122697 | 70240 | 652c77b5f789fb01ce90284ff88bcb8733b589a07941e58c44b00984df4fa1f6 |

A restricted-menu boundary checker is available in efx_two_row_closure_boundary.py. A single strongly-flexible cut does not always supply a viable cutter assignment no matter which of the other three blocks the chooser picks. With disjoint middle tiers, a positive cutter row (23,248,208,10,10,142,80,18,18,18) defeats all 216 such cuts as a universal two-eligible shortcut, but the full closed menu still succeeds. At overlap 4 (identical middle tiers) the cutter row (2590,1151,1151,1151,1151,2302,575,481,480,479) has an empty maximal closed menu under this specific plan rule. This is not an EFX counterexample. Exact-ratio perturbations also need separate treatment because some weak EFX comparisons used by prepared plans may flip on either side of the 5/3/1 point.

All four overlaps passed the independently regenerated exact rational-and-propositional replay. Totals: 504,252 DAG nodes and 287,008 verified inferences. The generated trace files are not required in the repository; they are reproducible from the exporter.
