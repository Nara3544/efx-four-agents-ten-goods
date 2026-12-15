# Complete EFX₀ from one regular row: four agents and ten goods

**Theorem.** Give four agents nonnegative additive real valuations on ten indivisible goods. Suppose there is **one** agent R whose sorted singleton values $r_1\ge\cdots\ge r_{10}$ satisfy
$$
 r_8+r_9+r_{10}\ \ge\ r_1+r_2 .
$$
The other three rows require no further hypotheses. There exists a partition into four labeled bundles $(B_i)$ with $v_i(B_i)\ge v_i(B_j\setminus\{g\})$ for every $i\ne j$ and every $g\in B_j$, including goods of zero value. Ties are allowed. R can be given a largest block, of size three or four; the size multiset can be chosen among $2233,1333,1234,1144$.

**Proof map.** The inequality means that every triple covers every pair for R. For each of the three other agents choose a favorite item, breaking ties consistently. If the chosen favorites are all the same, apply [COMMON](COMMON.md); if not, apply [DISTINCT](DISTINCT.md). These cases exhaust the possibilities. Both arguments use [REGULAR_PARTIAL](REGULAR_PARTIAL.md), which in turn uses [RESIDUAL9](RESIDUAL9.md). Every successful trial has one of the four listed shapes, with R in a largest block. ∎

**Reading order.**

1. [RESIDUAL9](RESIDUAL9.md): removing a dominant singleton; a three-agent nine-good lemma and an eight-good split.
2. [REGULAR_PARTIAL](REGULAR_PARTIAL.md): disjoint safe pairs via a cycle on distinct test goods, and a shared candidate singleton via transfer of unique acceptable triples.
3. [DISTINCT](DISTINCT.md): different favorite labels, including two agents competing for one label.
4. [COMMON](COMMON.md): a common favorite, forced second-choice bounds, and an exchange after two failed trials.

The proof does not require a computer. It does not settle unrestricted EFX₀ for four agents and ten goods. Any counterexample in this setting must strictly violate the displayed inequality in **every** row.
