# Complete EFX₀ on a shared three-tier cone

The following promised subcase of complete four-agent EFX₀ on ten goods is solved. All valuations are additive and nonnegative, every good is allocated, and every deletion is tested including any good of zero value. There is no external review or claim about unrestricted EFX₀.

**Theorem.** Two of the agents use the same label classes: a distinguished good x, four middle labels and five low labels. For each of those agents independently the values on the classes are h, m, ℓ, with
    2ℓ ≤ m ≤ 3ℓ, and either
    max(m+ℓ, 2m−2ℓ) ≤ h ≤ min(m+2ℓ, 2m−ℓ) (lower), or
    m+2ℓ ≤ h ≤ 2m (upper).
The other two agents may have completely unrestricted nonnegative additive values. Then there is a complete EFX₀ allocation with shape 2233, 1333, 1234, 2224 or 1144.

The two constrained rows need not be multiples of one another, and no condition is imposed on their relation to the outsider rows. For example they may be (h,m,ℓ)=(9,6,2) and (11,6,2). If ℓ=0 the row is identically zero. The theorem encompasses cases not covered by the near-favorite matching extension: when both ℓ>0 and h>m+ℓ, putting x in the anchors forces a shared unique eligible anchor, and leaving x out prevents any eligible anchor for either known row. When h<2m as well, neither known favorite pair-dominates.

**Two triangles.** When ℓ>0 normalize to ℓ=1. The section above is the union of a lower triangle L with vertices (3,2,1), (4,3,1), (5,3,1), and an upper triangle U with vertices (4,2,1), (5,3,1), (6,3,1) in (h,m,ℓ) coordinates. Their only normalized intersection is (5,3,1), which may use either template. When m<3 in the normalized section there is a gap 2m−1<h<m+2; it is not covered. For ℓ=0 choose either. Use the fixed template (9,6,2) for a lower row and (11,6,2) for an upper row. Thus there are three unordered side patterns; the mixed certificate is essential because the same-side certificates alone would not imply independent choices.

**Reusable candidate menus.** For each side pattern enumerate the given five shapes (634,200 labeled partitions). Retain each candidate satisfying EFX₀ for the two template rows. For every retained candidate check every known-row comparison at each of its three corners. These comparisons are linear in that row's (h,m,ℓ); by convexity and positive scaling the identical candidate is acceptable to the actual known rows. At zero all homogeneous comparisons are trivially satisfied. The mixed kernel verifies all nine corner combinations equivalently by independent per-row corner membership. No restriction on the known rows' valuations is used in any outsider comparison.

**Exact finite refutation.** Once the known owners have been filtered, any purported counterexample must fail every retained candidate due to an outsider comparison. Use 20 outsider singleton variables, all ≥0. Sort outsider 2 weakly descending inside the two common strata by relabeling those goods simultaneously. A strict failure against a nonempty rival trim is enough for each candidate; a singleton rival trim is empty and automatic. Choose one strict failure for each candidate and scale both outsider rows by a sufficiently large common positive factor to make all selected failures have unit gap. The 36 nonnegativity/order constraints and rejection clauses thus give an exact finite QF_LRA satisfiability reduction, valid even at zero. The proof kernels independently regenerate those clauses and verify typed proof traces via exact rational arithmetic.

| Side pattern | Labeled template-accepted plans | Unique rejection clauses | Exact DAG nodes | Checked proof rules |
|---|---:|---:|---:|---:|
| L,L | 55,980 | 27,530 | 123,925 | 69,775 |
| L,U | 50,020 | 32,830 | 86,666 | 47,141 |
| U,U | 46,820 | 22,990 | 151,413 | 89,509 |

For same-side menus interchangeable known owners quotient the plans by another factor of two before deduplication; the mixed menu uses no such quotient. See the three component theorem notes and code for per-trace hashes, commands, and proof details. Certificates are exact and source-reproducible, not Lean-formalized. All three rational proof replays and corner checks passed.
