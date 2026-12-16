# Complete EFX₀ when each agent has a pair-dominating good

**Theorem.** For four agents with nonnegative additive valuations on ten labelled goods, suppose each agent has a good valued at least as highly as every pair of other goods. There is a complete EFX₀ allocation. Equivalently, in each agent's ranked list of singleton values, the largest value is at least the sum of the second and third. The favorite goods need not agree. EFX₀ requires the inequality after deleting any good from another bundle, including a zero-valued good.

## Proof

Choose a designated good satisfying the condition independently for each row. Such a good is a favorite by nonnegativity: a rival singleton can be joined with one other rival good, so its value is at most that pair's. The largest rival pair is the sum of the two next-largest values. Choosing a different tied favorite does not change this test, and a zero row can designate any label.

- **4 or 3+1:** Three rows share a designated good. Apply the [three-row theorem](../three-cap/THREE_CAP.md), which leaves the fourth valuation unrestricted within the additive domain.
- **2+2:** Apply the [two-label theorem](../two-pair-cover/TWO_PAIR_COVER.md). Each favorite dominates every pair outside the two designated labels because those pairs exclude that favorite.
- **2+1+1:** Apply the [three-label theorem](TWO_ONE_ONE.md).
- **1+1+1+1:** Give each agent her own designated good. Add the remaining six goods to obtain sizes 3, 3, 2, 2. Every trim of another bundle has size at most two and avoids the comparing agent's designated good. That agent's full bundle value therefore covers it.

These cases exhaust all multiplicity patterns. No uniqueness of the designation is required; all comparisons are weak and zeroes are permitted.

## Review and reproduce

Start with the individual case proofs. The [independent 2+1+1 audit](AUDIT.md) checks the combined theorem as well as the three-label proof. The replicate commands are in each audit: [three rows](../three-cap/AUDIT.md), [two labels](../two-pair-cover/AUDIT.md), and [three labels](AUDIT.md). The scripts check local inequalities; they do not replace the case arguments or the cited three-agent existence theorem. No external peer review or unrestricted guarantee is claimed.
