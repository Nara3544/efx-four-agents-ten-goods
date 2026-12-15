# Reductions for a single regular additive row (4 agents, 10 goods)

All four rows are nonnegative additive. An EFX₀ allocation must give every agent at least the value, in that agent's row, of every one-good deletion (trim) from each other block, including when the deleted good is worth zero. A block satisfying those comparisons is called acceptable. Fix any consistent row-wise tie breaks. Write $M$ for the goods, and R for the agent whose three lowest singleton values sum to at least its two highest. Thus R accepts any triple against blocks of size at most three. Refer to [the nine-good lemma](RESIDUAL9.md) for its auxiliary split and residual construction.

## Sufficient conditions

Each of the following tests separately suffices for complete EFX₀. Denote the other three agents by $i=1,2,3$, and let $H_i$ be the highest singleton value in row $i$.

1. There are disjoint pairs $P_i$, one for each of the three agents, with $v_i(P_i)\ge H_i$.
2. Two of the three agents each value the same item $x$ at least as much as **every pair** outside $x$.
3. There are distinct agents D, E among the three and distinct goods $x,y$ such that D values $x$ and E values $y$ each at least as much as every triple outside $\{x,y\}$, in their respective rows.
4. One of the three agents values a good at least as much as every triple outside that good.

These are restricted, not universal, tests.

### 1. A cycle on three distinct test goods

Call a pair safe for $i$ if its value is at least $H_i$. Among all assignments of three disjoint safe pairs choose one maximizing $\sum_i v_i(P_i)$; no integrality assumption is needed because the choice set is nonempty and finite. Write $F=M\setminus\bigcup_i P_i$ for the four free goods. For each $i$, the value of $P_i$ covers every pair of $F$: replacing $P_i$ by a strictly better pair of $F$ would preserve safety and increase the sum.

Choose three distinct labels $g_1,g_2,g_3$ in $F$. For each $j$ test the allocation giving $P_j\cup\{g_j\}$ to $j$, $F\setminus\{g_j\}$ to R, and $P_i$ to each $i\ne j$. All three non-R agents cover all singleton trims by safety and all trims of R's block by the preceding replacement argument. R accepts its triple. The expanded holder $j$ covers even its own trims by monotonicity. Hence this test can fail only if some $i\ne j$ strictly prefers a two-good trim of $P_j\cup\{g_j\}$ to $P_i$. Draw an arc $i\to j$ for every such failure, retaining a witnessing trim.

If all three tests fail, every vertex has an incoming arc, so there is a directed cycle. Replace each pair of a cycle vertex by its witnessed trim from the successor's tested block. These replacements are disjoint from one another and from all unchanged pairs: the three tested blocks $P_j\cup\{g_j\}$ are pairwise disjoint by the distinct labels. Every changed row strictly improves, so all pairs stay safe and their total value increases, a contradiction. Thus a test succeeds.

### 2. Two potential singleton recipients

Call the two specified agents D, A and the third B. Put $N=M\setminus\{x\}$. Try giving $x$ alone to D and splitting $N$ into three triples for A, B, R; also try the same with D and A exchanged. If either trial succeeds, the singleton holder accepts all pair trims by hypothesis.

Suppose neither works. In every fixed partition of $N$ into three triples **D, A, B have the same unique acceptable triple** (acceptability within this partition). Indeed, A and B each accept at least a favorite triple by monotonicity. If they could choose distinct acceptable triples, R could take the last block, with D holding $x$. Two nonempty sets with no distinct representatives must be the same singleton. Repeating for D and B with A holding $x$ establishes the claim by their common row B.

Give $x$ to D and perform the construction of the nine-good lemma on A, B, R. Only D's comparisons against four-sets remain to be proved, since the singleton trims to the empty set. Let $P_A,P_B$ be the two top pairs **on $N$**.

* In the $2,3,4$ branch the four-set avoids at least one of $P_A,P_B$ entirely. In the initial trials a top pair was itself assigned; with distinct favorites the common pair is split between the two smaller blocks; in the common-favorite construction the small blocks contain $P_A$ before the last exchange and $P_B$ after it. For any trim $T$ of the four-set, form a triple partition of $N$ containing $T$ and a disjoint triple extending the avoided top pair (there are four spare goods). The latter triple is acceptable to its top-pair row since its value covers all pairs. Thus $T$ is rejected by D.
* In the $1,4,4$ branch the residual singleton $y$ covers, for its recipient, every triple of $N$ avoiding $y$. Each trim $T$ of either four-set avoids $y$. In any triple partition of $N$ containing $T$, the block containing $y$ is acceptable to that recipient: every rival trim extends to a triple avoiding $y$. Thus $T$ is again rejected by D.

Rejection in such a triple partition means $v_D(T)$ is strictly below the value of some pair in $N$, which is at most $v_D(x)$. This uses strictness only as the failure of a weak EFX₀ comparison and so covers ties and zeros. All D's comparisons follow.

### 3 and 4. Direct removal

For test 3, give the two singletons as specified. R uses the odd/even split of the remaining eight goods from the nine-good lemma, with the remaining agent taking a favorite side. Both sides are acceptable for R, the chooser covers the opposite side by monotonicity, and both singleton holders cover all three-good trims. For test 4, remove the singleton and use the nine-good lemma as in its stated consequence. ∎
