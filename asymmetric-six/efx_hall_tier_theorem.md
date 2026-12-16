# A shared three-level profile with outsiders

Four agents, ten goods, nonnegative additive values, and EFX₀ requiring every deletion. There is a complete EFX₀ allocation if two rows, after independent positive scaling, agree on this common three-level tier:

- a single anchor x valued 5;
- four common labels valued 3;
- five remaining labels valued 1.

The two outsider rows are completely unrestricted within the nonnegative additive domain. This is a **restricted chamber**, not an unrestricted guarantee. Every six-residual set contains a 1 in both identical rows. If x is chosen as an anchor, its row-wise gap of 2 to the second choice makes x the only eligible anchor for both. If x is left among the residuals, its value 5 exceeds every chosen anchor value, so neither row has an eligible anchor. Neither has a pair-dominant favorite (3+3>5). Thus this chamber supplies complementary coverage, rather than restating either theorem. It does not require the outsiders to pass regularity, respect these tiers, or create a common bottom layer.

For an exact instance in this chamber not covered by the current headline conditions, take outsiders (6,5,4,8,7,8,8,9,9,8) and (7,5,1,1,9,2,8,4,5,4). There is no regular row, no 1–4-label common bottom layer for any three rows, no distinct favorite matching, and the number of common types remains above five after dropping any one row. One complete EFX₀ allocation is ({0,5,6},{1,2},{3,7},{4,8,9}).

## Construction and finite obstruction

Normalize the two common-type rows to c=(5,3,3,3,3,1,1,1,1,1). Look for size multiset in {2233,1333,1234,2224,1144}. For each assignment keep it only if each of the first two owners covers every other bundle after any deletion. Equivalently, min(c(B₀),c(B₁)) ≥ max over j of c(Bⱼ)−min_{g∈Bⱼ} c(g). The equivalence still includes own-block trims (redundant by monotonicity). There are 634,200 labeled candidates before this filter and 69,260 after. Interchanging common-type owners yields exactly 34,630 representatives. Two such representatives may produce the same outsider formula; removing duplicates leaves 34,170 clauses.

Permute residual goods within the common level 3 and common level 1 separately to sort outsider 2's row descending in each tier. This does not change the type assumptions or the existence of a permitted assignment. Set 20 outsider variables to arbitrary nonnegative reals. Any failed candidate is rejected by an outsider, and that outsider strictly envies a trim of a rival. A singleton rival is never a blocker, so one need not include deletions from these. If all candidates fail, select one strict violation for each; since there are finitely many, multiply both outsiders' rows by a sufficiently large positive factor to make every chosen failure gap at least 1. Scaling a row does not change its EFX₀ comparisons. Thus a hypothetical counterexample yields a solution to the 36 domain/order inequalities and 34,170 rejection clauses. Conversely any solution to that system fails each candidate by at least 1. This works directly at zeros and ties and does not require a density argument.

The checked QF_LRA refutation therefore certifies the claim. Two solver paths independently return UNSAT: once with explicit common-type row variables, retaining all 69,260 oriented assignments and adding same-tier order symmetry, and once with common-type rows substituted and identical-clause deduplication. These are exact real-arithmetic runs, not sampled or bounded grid evidence. This statement assumes the specified fixed common tier (ratios 5:3:1); no claim is made about variable gaps or distinct middle-tier sets.

## Review

The trace exporter `efx_hall_tier_export.py` regenerates the 34,170 clauses and emits a candidate proof DAG. The independent checker `efx_hall_tier_kernel.py` groups subsets by ordered block sizes instead of iterating all permutations of each size multiset, checks the full candidate counts independently, and replays the typed proof rules with exact rational arithmetic. Its source-only replay uses no Z3 supplied proof as an unchecked premise. Running the exporter requires libz3.so.4; checking a supplied trace uses only Python standard library.

```bash
set -euo pipefail
python3 efx_hall_tier_export.py | python3 efx_hall_tier_kernel.py
```

**Role of other shapes.** The shape 2233 alone is insufficient even in this chamber. Take the two outsiders to be identical with value 4 at label 1 and 1 elsewhere. The exhaustive exact check rejects every such partition. On these fixed rows, allocation ({0,2},{3,4},{1,5},{6,7,8,9}) is EFX₀ with shape 2224.

**Proof trace replayed successfully.** The documented exporter using Z3 4.13.3.0 returned UNSAT in about 183 seconds. The compact JSON including final newline was 6,994,152 bytes, SHA-256 `c46b6fa292dce90e33f4089b31ac0aec024f76de1790618aa2e7eb4b687ceb6d`; the rational kernel accepted all 188,947 nodes and 109,875 proof steps. An alternate `QF_LRA` solver construction yielded a second successfully checked trace of 6,416,177 bytes, SHA-256 `edebde53b378abd121d8bb9c3c577eab202731771fb9fb0bb316199eb7fff83a`, 170,403 nodes and 102,463 proof steps. Both kernels regenerate every assertion before checking and require an unconditional contradiction. The hashes identify the traces; replay is the validity check. Exact witness and 2233-only obstruction replay in `efx_hall_frontier_verify.py`. These are computer-assisted results, not Lean-formalized or externally peer-reviewed.


**Follow-up:** [All six products of the three triangles](efx_hall_tier_cone_mid_theorem.md) extend this fixed-ratio result to the full shared-tier wedge. The [two outer triangles](efx_hall_tier_union.md) describe an intermediate result.
