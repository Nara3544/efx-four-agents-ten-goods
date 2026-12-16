# A near-favorite matching suffices, with at most one adjacent exchange after cycle elimination

**Theorem.** Four agents have arbitrary nonnegative additive valuations over ten goods. Choose four candidate anchors Q, leaving six residual goods R. Write Mᵢ=max_{g∈R} vᵢ(g), mᵢ=min_{g∈R} vᵢ(g). Agent i regards q∈Q as eligible when

1. vᵢ(q) ≥ Mᵢ; and
2. vᵢ(q) ≥ max_{p∈Q} vᵢ(p) − mᵢ.

If the bipartite eligibility graph has a perfect matching, there exists a complete EFX₀ allocation giving every agent exactly one anchor and at least one residual good. The final matching need not be eligible. In particular, the statement does not require all anchors to be close in every row: the values of unchosen anchors may be arbitrarily low. It does not decide the unrestricted problem.

**Construction and reduction.** Start with any eligible matching. In its strict anchor-envy graph draw i→j if i values j's assigned anchor strictly more than its own. Rotate any directed cycle so all cycle members strictly improve. Eligibility persists because the threshold in each row is fixed. There are only 24 matchings, and no repetition is possible since all rows weakly improve and some strictly improve at each step. Thus a matching with an acyclic strict envy graph is reached. Order the agents so all strict edges point to earlier agents (reverse topological order). Label them 0,1,2,3 and label the current anchor of agent i by qᵢ.

We prove that **for any such order**, the identity anchor assignment or one of the two end transpositions (0↔1 or 2↔3) admits a valid nonempty residual assignment. Search these three possibilities and the 1,560 residual surjections; direct comparison of the final bundles is sufficient. No assumption that an exchange preserves eligibility is made, and an exchange does not have to be an envy cycle.

Write xᵢg=vᵢ(g) for residual singletons, tᵢ=vᵢ(qᵢ). In row i, anchor values for j<i are at most tᵢ+mᵢ; values for j>i are at most tᵢ. Replace **each entry with |j−i|≥2** by its indicated upper bound. This can only make the desired conclusion harder: none of the three tested permutations gives qⱼ to i for such j, so the value only ever appears in a rival bundle. Deletion of that anchor itself removes the entry. We keep all adjacent entries variable; the entries for 0↔1 and 2↔3 can change sides. The middle pair is retained for a uniform parameterization.

**Exact finite check.** Use a variable uᵢ with 0≤uᵢ≤xᵢg for all g (the actual profile takes uᵢ=mᵢ). Parameterize the strengthened anchor values by tᵢ+dᵢⱼ, with

- dᵢᵢ=0, tᵢ≥xᵢg for all g;
- dᵢ,ᵢ₊₁=−aᵢ, with 0≤aᵢ≤tᵢ, if i<3;
- dᵢ,ᵢ₋₁=bᵢ, with −tᵢ≤bᵢ≤uᵢ, if i>0;
- dᵢⱼ=uᵢ for j<i−1 and dᵢⱼ=0 for j>i+1.

Let p map agents to their final anchor indices and P be a residual surjection. EFX₀ for i against j asks

- vᵢ(Pᵢ)+dᵢ,p(i) ≥ vᵢ(Pⱼ∖{g})+dᵢ,p(j) for every residual deletion g∈Pⱼ;
- vᵢ(Pᵢ)+dᵢ,p(i)+tᵢ ≥ vᵢ(Pⱼ) for the anchor deletion.

The following omissions in the formula are justified. If p(i)=i and |Pⱼ|=1, the anchor deletion is automatic by tᵢ≥Mᵢ, and the other deletion by vᵢ(Pᵢ)≥uᵢ. If p(i)=i and |p(j)−i|≥2, then dᵢ,p(j)≥0, so any residual deletion inequality together with tᵢ≥Mᵢ implies the anchor deletion inequality. The latter reasoning needs a nonempty rival residual bundle, guaranteed by construction. When p(i)≠i both types of deletion are always retained.

For positive residual singletons, a failure on all 3×1,560 candidates selects a strict violation in each candidate from the retained inequalities. By positive scaling, all these finitely many positive violation gaps and all residual singleton values can be made at least 1. Sort row 0 weakly descending by a common permutation of residual labels. The lifted property does not distinguish residual labels. Hence a counterexample gives a model of the 93 domain assertions and 4,680 disjunctive violation clauses in the [exporter](efx_hall3_export.py). A separate [rational replay kernel](efx_hall3_kernel.py) regenerates all 4,773 input clauses by a different enumeration, checks the proof DAG, and requires an unconditional contradiction. This rules out any such model.

For arbitrary zeros, add ε>0 to every one of the ten singleton values in every row. Both eligibility tests remain true for the same matching, and the chosen acyclic order is unchanged since all pairwise anchor differences stay fixed. The result for positive residuals gives one of the same three permutations and a nonempty residual allocation. Some exact assignment recurs along a sequence ε→0; all its EFX₀ comparisons are weak and continuous, even for originally zero-valued goods, so it works at ε=0. This uses the original profile before any strengthening of far-off-diagonal entries.

**Verification.** Regenerate with Python 3.11+ and libz3.so.4 (tested 4.13.3.0). The exporter is untrusted. Given JSON, only Python's standard library is needed for checking. The checker uses the same typed, acyclic proof grammar and exact rational Fourier–Motzkin arithmetic as the graph-classification kernel; it reserves 40 variable slots (including two unused slots; only 37 variables occur in this trace) and independently rebuilds its input. Reproduction in Bash:

```bash
set -euo pipefail
python3 efx_hall3_export.py | python3 efx_hall3_kernel.py
```

The replayed compact JSON trace including its final newline has SHA-256 `eb3da56ec9c607a4f2f153e6569899452c30c0369ec33e5f9436f6735a8a0e67`, 266,260 nodes, 199,697 checked proof steps. The hash identifies the trace, not its validity. No binary trace is required in the repository; the sources regenerate it. Solver versions can produce different, possibly unsupported proofs. This is computer-assisted, not a claim of novelty, Lean formalization, or external review.

## Why both end swaps appear

For a prescribed admissible order, neither end swap can simply be dropped even if one allows a middle swap instead. Run `python3 efx_hall3_swaps.py` for the two explicit positive integer profiles. It checks the diagonal eligibility and order and enumerates all 4⁶ assignments of the six residual goods for the identity and each of the three individual adjacent swaps. In the first profile only 2↔3 works among these choices (55 surjective residual assignments; 56 allowing empty blocks), and in the second only 0↔1 works (20 in both counts). This is a statement about this particular menu and order, not about every possible order or non-adjacent exchange.

## Sharpness of the coefficient for the nonempty-residual conclusion

Replacing mᵢ by αmᵢ in the eligibility test cannot give the same guarantee for any α>1. Let all agents agree on six unit residual values and four anchor values 1+α,1,1,1. Every matching is then eligible with the relaxed coefficient. If the high-anchor holder has r≥1 residual goods, deleting any such good from the holder’s bundle leaves value r+α. Every other holder needs an integer number of residuals at least r+α−1>r, hence at least r+1. The total would be at least 4r+3≥7, impossible. The example does not obstruct ordinary EFX₀: give the high anchor alone and two residuals with each remaining anchor. The sharpness is solely for the stated one-anchor, nonempty-residual conclusion.
