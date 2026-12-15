# A nine-good residual lemma with one regular row

**Lemma.** Let A, B and R be three agents with nonnegative additive valuations on a set $M$ of nine goods. Assume only that R's three least valuable goods together are worth at least as much to R as R's two most valuable goods. There is a complete EFX₀ allocation whose bundle sizes are $3,3,3$, $2,3,4$ or $1,4,4$. R gets a largest bundle.

A block is acceptable to an agent if its value to that agent covers the value of every other block after deletion of any one item, including a zero. Adding comparisons with deletions of the agent's own block is harmless by monotonicity. Call such a deletion a trim. Fix arbitrary consistent tie breaks in each row when taking favorites. In an additive row the largest trim of a block consists of all but a least valuable good.

## Two facts about R

* Any triple covers every pair for R, so in a $3,3,3$ partition R can take any block. R can likewise take the four-set in any $2,3,4$ partition.
* On any eight remaining goods, R can split them into two four-sets, both acceptable to R against one another. Write $a\ge b\ge c\ge d\ge e\ge f\ge g\ge h$ for their values to R, using the same symbols for the goods. Then $f+g+h\ge a+b$, so $f+h\ge a$ since $b\ge g$. Give the odd positions to one block and the even positions to the other. The former weakly dominates the latter in value, and $b+d+f+h\ge c+e+a$ covers the former's largest trim.

## Proof

First test partitions into three triples. If A and B can choose distinct acceptable triples, R takes the last one and we are done. Suppose no such partition works. **In every triple partition, A and B have the same unique acceptable block.** Indeed each has at least one (a favorite), and any two nonempty sets of choices without a distinct pair of representatives are the same singleton.

For $i\in\{A,B\}$, write $P_i$ for i's two top goods, and $x_i$ for i's favorite good. Any triple containing $P_i$ is acceptable to i since its value covers that of every pair. The following two statements are consequences.

1. For every triple $T$ outside $P_i$, $v_i(T)<v_i(P_i)$. Otherwise extend $P_i$ to a triple disjoint from $T$ and partition the remaining three goods as the third block. Agent i accepts both the first triple and $T$, contradicting uniqueness.
2. $P_A$ and $P_B$ intersect. Otherwise they extend to disjoint triples, contradicting the common choice.

Give A the pair $P_A$, B the favorite triple outside $P_A$, and R the remaining four goods. A covers all trims by statement 1 and monotonicity. B covers the trims of R by choice, so the only possible failure is that a good of $P_A$ is strictly better for B than B's triple. Try the reverse roles as well. If both fail, then for each $i$ and the opposite agent $j$ we have

$$
 x_i\in P_j,\qquad v_i(x_i)>\max\{v_i(T): |T|=3,\ T\cap P_j=\varnothing\}. \tag{*}
$$

Indeed every top good must lie in $P_j$, since any good outside is covered by the best outside triple.

**Distinct favorites.** If $x_A\ne x_B$, both pairs equal $\{x_A,x_B\}$. Give A the pair consisting of $x_A$ and A's favorite good $d$ outside this common pair. Give B a favorite remaining triple, including $x_B$, and R the residual four-set. B covers every singleton and every trim of R. A covers every trim of R by (*) and covers the largest trim of B because $x_A$ covers $x_B$ and $d$ covers each of B's other goods in A's row. This works.

**Common favorite.** Write $x=x_A=x_B$. If A's favorite triple outside $x$ is worth at most $v_A(x)$, give A the singleton $\{x\}$. Let R split the remaining eight goods by the two-four-set rule, and B take a favorite side. A covers every possible three-good trim by hypothesis, B and R accept their sides, and the singleton's only trim is the empty set.

Otherwise, let $T$ be A's favorite triple outside $x$, including A's second favorite item. Give A $T$, B the pair $\{x,d\}$ where $d$ is B's favorite item outside $T\cup\{x\}$, and R the remaining four goods. A covers the pair trims since $v_A(T)>v_A(x)$, and covers the four-set trims by choice. B covers the four-set trims by (*) since R's block avoids $P_A$. If B accepts $T$'s trims we are done.

In the remaining case, let $U$ be B's top two goods outside $x$. Rejection implies

$$
 v_B(U)\ge \max_{g\in T}v_B(T\setminus\{g\})>v_B(x)+v_B(d).
$$

Give B $U$ instead. Give A $x$ and any two goods $e,f$ outside $U\cup\{x\}$ each worth at most $v_B(d)$ to B. These exist: the five goods outside $T\cup\{x\}$ all satisfy the bound and at most two belong to $U$. Give R the remaining four goods.

B covers A's trims since $v_B(x)$ is the largest singleton value in B's row and $v_B(U)>v_B(x)+v_B(d)$. B's best triple outside $U\cup\{x\}$ is worth at most B's best triple outside $P_A$. More explicitly, if the ordered singleton values in B's row are $b_1\ge\cdots\ge b_9$, the former maximum is $b_4+b_5+b_6$ and the latter is at least $b_3+b_4+b_5$. By (*) each trim of R is therefore worth less than $v_B(x)<v_B(U)$. Finally A covers the pair trims by holding $x$ and the four-set trims by (*) since R's block avoids $P_B$. This completes the proof. ∎

**Consequence for four agents and ten goods.** Suppose one row R satisfies the same bottom-three versus top-two inequality and another row D values a favorite good $x$ at least as much as D's three favorite goods outside $x$ together. All four rows are nonnegative additive. Give D the singleton $\{x\}$ and apply the lemma to the remaining nine goods. Restriction preserves R's inequality, since the low-end sum cannot decrease and the high-end sum cannot increase. Every other block has size at most four, so D covers all its trims. The singleton trims to the empty set, introducing no violation for the other agents. No claim is made here for the case in which R is the only tested row and the other three are unrestricted.
