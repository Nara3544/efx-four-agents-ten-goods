# Mixing the lower and upper near-anchor tier cones

This verifies the cross-product missing from the two same-side common-tier cone results. Four agents, ten goods, each valuation nonnegative and additive. Two agents use the same label classes (one top x, four middle labels, five low labels). In each such row write (h,m,ℓ) for the respective values.

For a lower-cone row assume
    2ℓ ≤ m ≤ 3ℓ, max(m+ℓ,2m−2ℓ) ≤ h ≤ min(m+2ℓ,2m−ℓ).
For an upper-cone row assume
    2ℓ ≤ m ≤ 3ℓ, m+2ℓ ≤ h ≤ 2m.
The other two rows are arbitrary. The two same-side combinations already have exact certificate replays. This note proves the cross-product consisting of **one row in each cone**; never combine the two same-side statements as though they implied the cross-product.

**Reduction and candidate transfer.** Use the same five shapes 2233,1333,1234,2224,1144. Filter the 634,200 labeled candidate partitions against the fixed lower template (9,6,2) on row 0 and the fixed upper template (11,6,2) on row 1. This leaves 50,020 labeled partitions and 32,830 distinct outsider rejection clauses. Do not swap the two known owners: the templates are different. The first row's low-normalized triangle corners are (3,2,1),(4,3,1),(5,3,1), the second's are (4,2,1),(5,3,1),(6,3,1). Every one of 258 accepted tier-count signatures works for all nine corner combinations. Homogeneous linearity in each row therefore transfers every accepted template partition to independently chosen rows in the two respective cones, including ℓ=0. Independent kernel base regeneration checked all 32,866 assertions (32,830 formulas and 36 domain/order assertions) and every corner inequality. No proof mechanism presumes the outsider rows agree with each other.

**Candidate refutation.** A failure must select a strictly failing outsider comparison for every candidate. Common unit-gap scaling, common-type relabeling within each tier to weakly sort the first outsider, and handling of zero-valued goods have the same justification as in the earlier verified cone notes. The formulas have only 20 arbitrary outsider singleton variables; the known rows are eliminated by the exact template filter. Run `python3 efx_hall_tier_cone_mixed_export.py | python3 efx_hall_tier_cone_mixed_kernel.py` under Bash `set -o pipefail`.

**Certificate passed.** The exact trace exporter (libz3 4.13.3.0) returned UNSAT in 76.347s, with 2,949,647 bytes of compact JSON including its final newline and SHA-256 `b4691584e1431a6afe99d58c43ee8eca412eecdc1dbdd5469bed63f1bf619968`. The kernel checked all 86,666 DAG nodes and 47,141 proof steps; the nine corners are covered by the independent exact reconstruction. An additional non-proof run returned UNSAT in 131.545s. Combining the three side patterns allows independent choice of either cone, with the separate lower or upper inequalities listed above. The interval 2m−ℓ<h<m+2ℓ when m<3ℓ is excluded. This neither varies the known label classes nor decides the unrestricted EFX problem.
