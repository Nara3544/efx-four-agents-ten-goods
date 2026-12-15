# A sharp threshold for EFX with one secretive agent

**Result.** For each n ≥ 3, a partition that protects the n−1 known agents under every choice of the remaining agent is guaranteed precisely when the number of goods m satisfies **m ≤ n+2**. The positive side allows arbitrary normalized monotone set valuations, ties and zero-valued goods. The negative side uses strictly positive additive values only. For n = 2 the guarantee holds for any m.

This concerns a **stronger problem** than ordinary EFX. The counterexample rules out choosing the partition *before* learning one agent's preferences. It does not rule out choosing a different partition once all preferences are known.

## 1. Definitions and a matching observation

Let n agents divide m indivisible goods into n indexed blocks, possibly empty. Each valuation v is normalized (v(∅) = 0) and monotone under inclusion. Agent i accepts block B if

    v_i(B) ≥ v_i(C ∖ {g})  for every other block C and every g ∈ C.

This convention tests deletion of every good, including those of zero value (EFX₀). The same inequality for C = B is automatic. A block is **available** if the other n−1 blocks can be bijectively assigned to the known agents so that they all accept their blocks. The unused block remains subject to every comparison.

For any fixed partition the following are equivalent:

1. Every block is available. This is the *secretive* requirement: the last agent may select any block; the known agents' assignment may adapt.
2. Every block containing at least two goods is available.
3. For every possible monotone valuation of the last agent, there is an EFX₀ assignment of this same partition to everyone.
4. Statement 3 holds for every strictly positive additive valuation of the last agent.

**Proof.** 1 implies 2. For the converse, form the acceptance graph between known agents and blocks. If no block has two goods, every agent accepts every block. Otherwise, every known agent accepts at least her most valuable block of size ≥ 2: smaller blocks leave zero after deletion. For any nonempty set S of known agents, some block B of size ≥ 2 neighbors S. By 2 there is a matching of all known agents avoiding B. Consequently S has at least |S|+1 neighbors. Deleting any block leaves Hall's condition, which proves 1.

Under 1, give the last agent a favorite block; this proves 3. Clearly 3 implies 4. If B of size ≥ 2 were unavailable, assign its goods utility 1 each for the last agent and all other goods utility 1/(m+1) each. Only B can be accepted by that agent, contradicting 4. ∎

## 2. Positive side, m ≤ n+2

If m ≤ n, use singletons and empty blocks. For m = n+1, have the known agents pick one favorite remaining good each in any serial order, leaving one pair. The pair is available because each picker weakly prefers her singleton to either good in the pair. Section 1 finishes the proof.

Now let m = n+2. Fix a total order to break singleton ties for each agent, used consistently throughout. Consider serial orders of the n−1 known agents, each taking a favorite remaining good.

**Four remaining goods.** After the first n−2 picks, one known agent i remains. Write S for the set of picked items. Let x be i's favorite of the four remaining goods, and P a pair of maximum value to i from the three goods other than x.

* If v_i(P) ≥ v_i({x}), make the two pairs P and its complement among the four. Both pairs are accepted by i, since either is worth at least the most valuable remaining singleton. All preceding pickers accept their singletons against both pairs. Hence both pairs are available and we are done.
* Otherwise v_i({x}) exceeds the value to i of every pair from the unused triple after i picks x. Call this the dominance inequality.

If, after the same picked set S in two orders, the last pickers have different favorites x and y, split the four remaining goods into two pairs separating x from y. The resulting partition is the same for both orders: singleton blocks indexed by S and the two pairs. To make either pair available, give the opposite pair to the last picker whose favorite it contains, using the earlier singleton assignment from that order. Both pairs are available, so again we are done.

**Order independence.** Suppose neither successful two-pair construction occurs. Then the last pick depends only on S, not on the order that produced S. We claim that the set of all n−1 picked goods is independent of the serial order.

Prove this by induction on the number of agents remaining after any fixed prefix. It holds for at most one. For two or more, the induction hypothesis gives a fixed final set for each possible next picker. Compare two possible next pickers i and j, and put all other remaining pickers into a fixed list L.

* If their current favorites differ, the continuations (i,j,L) and (j,i,L) pick the same first two goods in opposite order and then continue identically.
* If their favorites agree, compare (i,L,j) and (j,L,i). The first good is identical, then all of L make identical picks. Both final pickers see the same S, hence make the same final pick.

This proves the claim.

**Three remaining goods.** Fix any full order, use its known agents' singleton assignments, and let T be the unused triple. For any known agent i move her to the end, preserving the other agents' relative order. T is unchanged. Every predecessor she originally had still picks the same good, so i's last pick is no better for her than her original pick. By the dominance inequality her last pick beats every pair from T. Her original singleton therefore passes every deletion test against T. This holds for all i. Give T to the secretive agent; T is available, which suffices by Section 1. ∎

### Constructive complexity

Testing all orders is unnecessary. Run one baseline order and each order formed by moving one picker to the end. Check the two-pair construction on each. If the unused triples agree, the preceding dominance argument works. If two orders have different unused triples, retain a pair of such orders and remove their common prefix from consideration. For their differing next agents i and j, generate the two bridge orders from the induction above with the prefix restored. Either these yield a successful two-pair construction or they have equal final picked sets. In the latter case at least one original order differs in picked set from its corresponding bridge order with the **same next agent**. Continue with this new pair; the common prefix strictly increases. This uses O(n) serial orders, each simulable with O(n²) singleton comparisons and a constant number of pair queries. The last unknown valuation never enters the construction.

## 3. Negative side, n = 3 and m = 6

Take the following positive additive values for the two known agents.

| Agent | X | Y | C | D | E | F |
|---|---:|---:|---:|---:|---:|---:|
| A | 12 | 1 | 8 | 6 | 1 | 3 |
| B | 1 | 12 | 8 | 1 | 6 | 3 |

The rows are symmetric under exchanging X with Y and D with E. Suppose every block of size at least two were available. An empty block is impossible: when the unknown agent takes a nonsingleton, a known agent would hold the empty block and fail against that nonsingleton. Only three shapes remain.

**4+1+1.** Give the four-block to the unknown agent. Each known agent needs a singleton dominating every three-item subset of the four-block. If X is in the four-block, A cannot meet this requirement; similarly for Y and B. Thus the four-block is CDEF and A values CDF at 17, exceeding even 12.

**2+2+2.** Each known agent must accept at least two pairs, else removing her sole acceptable pair leaves no assignment. A therefore needs an acceptable pair not containing X. It must be worth at least 12, because the pair containing X can be reduced to X. Only CD works. Symmetrically B needs CE. These pairs intersect.

**3+2+1.** When the unknown agent takes either nonsingleton, the known agent receiving the singleton must hold her unique favorite good; any other choice leaves that favorite in a nonsingleton from which some other good can be deleted. Thus by symmetry the singleton is X and always goes to A. Agent B must be able to receive either nonsingleton.

* If Y lies in the triple, B's pair must be worth at least 12. Only CE works. But YDF retains YF worth 15 after deleting D, exceeding the value 14 of CE.
* If Y lies in the pair, the triple must be worth at least 12 to B, so must contain C (DEF is worth 10). It cannot contain D as well, because A values CD at 14 > 12. The triple is therefore CEF. The pair YD is worth 13 to B, below the value 14 of CE left after removing F.

All shapes are impossible. ∎

## 4. Lifting the obstruction

For n ≥ 3 and m = n+3, add d = n−3 dummy goods and d additional known agents. A and B give each dummy value 1/2. Each added agent values each dummy at 7 and each original good at 1.

If any nonsingleton contained a dummy, give it to the unknown agent. At least one added agent then has no dummy, hence value at most 6, and fails the EFX₀ test against that block after deleting any good other than its dummy. So the d dummies must be singleton blocks.

Three blocks now partition the six original goods. For any nonsingleton among these blocks, give it to the unknown agent. Neither A nor B can receive a dummy singleton: each values a dummy at 1/2, whereas every old nonsingleton retains value at least 1 after a deletion. Thus the additional agents must hold the d dummy singletons, and every old nonsingleton would be available in the six-good example, a contradiction.

For any larger m, first multiply all known values at m = n+3 by 2 to make them integers, then add the extra goods at value 1/(m+1) each to every known agent. Restrict a proposed partition to the original n+3 goods. Some old nonsingleton B is unavailable. Its enlarged block remains unavailable: any assignment giving it to the unknown agent induces an old failed comparison of integral gap at least 1, whereas the total extra own value is less than 1 and rival values cannot decrease. ∎

## 5. Two agents and context

For n = 2, the one known agent can partition any number of goods into two blocks both acceptable to her. Choose a partition maximizing the lexicographically smaller pair (v(B), |B|) of its two blocks. If the worse block fails the EFX₀ condition, move the offending good from the better block into it. The worse block's pair strictly increases by monotonicity and larger size, and the diminished block remains strictly better in value than the old worse block. This contradicts maximality. The better block automatically passes. The case n = 1 is vacuous.

The information model follows [Arunachaleswaran, Barman and Rathi, *Fair Division with a Secretive Agent*](https://arxiv.org/abs/1811.10859), who address EF1 for indivisible goods. The threshold above concerns EFX₀, requiring every deletion, not the existence of one suitable deletion. The proof is self-contained apart from Hall's marriage theorem. No novelty or priority claim is intended.
