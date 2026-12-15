# Four-agent EFX₀: a weak-order bottom layer with one free observer

**Scope.** This is a restricted extension lemma, not a solution of the general EFX conjecture or the unrestricted four-agent, ten-good case. Its proof combines the reduction below with independently replayable propositional refutations. The verifier uses only the Python standard library.

## Claim

EFX₀ means that for each agent i and each item g in another agent's bundle, i values her own bundle at least as highly as the other bundle minus g. This includes items of zero value to i.

Suppose four agents already have an EFX₀ allocation of a set H of indivisible goods, for nonnegative additive valuations. Let T be a set of k new goods, 1 ≤ k ≤ 4. Suppose three agents, numbered 0, 1, 2, satisfy

    v_i(h) ≥ v_i(t)  for every h ∈ H and t ∈ T.

Agent 3 is unrestricted. See below for the one- and two-good hand proof for arbitrary n, including the stronger variant with monotone valuations. In particular the goods in T can differ in value and ranking across all four agents. Then there is a complete EFX₀ allocation of H ∪ T in which

* every agent keeps at least her original utility;
* the four old bundles are permuted as intact blocks (empty blocks allowed), and the new goods are assigned to those blocks;
* agent 3 does not envy any other bundle containing a new good, even before deletion of a good.

The last property is a strengthening only in relation to bundles that received a new good.

**Corollary for ten goods.** If three of four agents have a common set of k bottom goods, 1 ≤ k ≤ 4, the four-agent ten-good instance admits EFX₀. The remaining 10−k goods have EFX₀ by [Alkassar, Fouz and Mehlhorn, Theorem 1](https://arxiv.org/abs/2608.08590). For k ≥ 2 one may instead use the independent n+4 result for monotone valuations of [Cui, Wang and Wei, Theorem 1.1](https://arxiv.org/abs/2612.20620). Bottom sets may be weak: ties across the cut are permitted.

**Layered corollary.** The extension can be iterated: partition the goods into ordered layers of at most four goods each. At each step three agents must weakly prefer every good in preceding layers to each good in the next one; the exceptional agent may change at every step. Starting from a valid allocation of the first layer gives complete EFX₀ for arbitrarily many goods. The first layer can alternatively be any set known to admit EFX₀.

## Reduction

Label old blocks by their current owners. For observer i the option (a,U) means old block a with bonus set U ⊆ T attached, with total value

    w_i(a) + Σ_{g∈U} b_i(g).

Here w_i(a) is the old value, b_i(g)=v_i(g) ≥ 0. It suffices to reason in the following strict order for each observer: compare the displayed value, breaking ties lexicographically by (i) the indicator a=i, (ii) the block index a, (iii) the integer bitmask of U given an arbitrary initial item indexing. Thus each distinct option has a strict order; every strict preference implies weak preference for actual values, and any strict inequality of actual values is preserved. Adding any bonus strictly improves an option in this order, even when its value is zero. Two options remain ordered the same way upon cancelling bonuses common to both; for equal base blocks the comparison depends only on their bonuses. Item and agent labels can subsequently be renamed while transporting the orders, without recomputing tie breaks.

Remove strict envy cycles among the first three agents by rotating their old bundles around a cycle when each agent strictly prefers the next old bundle in actual value. Each rotation improves all its members; it can only improve the EFX₀ inequalities since the set of bundles is unchanged. The process ends by finiteness. Use the resulting ownership as the labels in the preceding paragraph. In the acyclic graph draw i→j when i strictly prefers j's old bundle in actual value and i,j<3. A topological ordering relabels the first three agents so that agent i strictly ranks her base above each earlier base j<i in the tie-broken order. The exceptional row has no such restriction. Index bonuses so that observer 0 strictly prefers each singleton bonus to the next one (using a fixed common base). Transport the orders as above.

For a proposed permutation p of base blocks and assignments of the bonuses, let X_i denote i's new option. Require, in those strict orders allowing equality of identical labels:

1. X_i ranks at least as high as (i,∅) for every i.
2. For each i<3 and each bonus g assigned to j≠i, X_i ranks at least as high as X_j with g removed.
3. For each j≠3 receiving at least one bonus, X_3 ranks at least as high as X_j.

If these tests hold, all agents weakly improve in actual value. Deletions from unchanged old blocks are still covered by old EFX₀. For any augmented foreign bundle, deleting an old good weakly reduces its value at least as much as deleting any attached bonus, as viewed by i<3. The exceptional agent already passes the stronger test. Hence the result is EFX₀, including zero-valued deletions.

## Exact finite check

There are 4·2^k options per observer. For each i and ordered pair of distinct options introduce a signed literal “i strictly prefers the left option to the right”, identifying reversals by negation, cancelling common bonuses, and replacing a shared base label by 0. Comparisons of identical options are false. Prohibit directed triangles in either direction; for a strict tournament this is transitivity. Include the order units above. For each of the 24·4^k possible plans append one disjunction saying that at least one of tests 1–3 fails. A counterexample induces a satisfying assignment. Other preference orders not arising from real-valued utilities may also satisfy the order axioms; this cannot compromise an UNSAT proof.

The file verify_bonus.py reconstructs this formula directly, then checks every line of bonusK.rup.gz. A line gives a clause C, a zero delimiter, a list of earlier 1-indexed clause references, and a final zero. Under the simultaneous negations of all literals of C the references must be successive unit implications followed by a contradiction. Thus C follows from the previous clauses by reverse unit propagation. The final clause must be empty. The proof contains no floating point steps and the generator and SAT solver are not trusted. The verifier explicitly raises errors rather than relying on Python assertions.

If using the source-only bundle, follow **Reproducing the search** below first. With the certificate files present, run:

    python3 -I -S verify_bonus.py
    python3 -I -S verify_negative.py
    python3 -I -S test_verify.py
    python3 -I -S verify_partial.py
    python3 -I -S verify_no3.py

For individual k, use e.g. `python3 -I -S verify_bonus.py 3`. The main verifier does not depend on the other scripts. The negative control tests intentionally corrupt the smallest certificate and require rejection.

## A direct proof for one or two new goods and **any** number of agents

For nonnegative additive valuations, all agents but one, denoted by E, weakly rank every old good above every new one. No restriction on E is needed. We prove the same three conclusions for one or two new goods.

As in the main claim, start from any EFX₀ allocation of H. Call a state *valid* if it reassigns each old block intact, uses the chosen subset of bonuses, is EFX₀, gives nobody less than initially, and E does not envy any augmented block. Write A+x for a block A plus a bonus x. In the strict envy graph draw an arc u→v when u strictly prefers v's current bundle to her own. Rotate whole bundles on directed cycles until this graph is acyclic. This terminates by strict improvement and finiteness, and preserves validity: the bundles are unchanged as a collection and everyone weakly improves. Even if E gives away her own augmented block, she now has something better.

A *source* is a vertex with no incoming arc. Every agent weakly prefers her current bundle to a source's bundle. Along a directed path from a source s to a vertex r, we can give each nonterminal vertex its successor's bundle, freeing s's bundle and leaving r to be assigned a new one. The path may have length zero.

**Insertion rule.** If an unaugmented source A reaches E, give it a new good z. If E is the source or does not envy A+z, leave the assignment unchanged apart from this insertion. Otherwise shift the path and give A+z to E. The state remains valid: all utilities weakly improve; E is protected; and every ordinary observer values any deletion from A+z at most as much as A. This proves the one-good case because some source reaches E.

For two goods, call E's weak favorite x and the other y. Insert x by the rule and eliminate cycles. If a bare source reaches E, insert y and finish. Otherwise the unique augmented block A+x is a source and reaches E. In particular **everyone**, E included, weakly prefers her current allocation to A+x. E therefore also weakly prefers it to A+y.

We will use a second insertion rule: if an augmented source A+x reaches E and nobody strictly prefers A+y to her current bundle, we can place y with A+x and if needed shift to E exactly as above. Indeed, every ordinary observer has enough utility to cover both A+x and A+y, which dominate all one-good deletions from A+x+y. This rule works with x and y interchanged as well.

There are now three cases:

1. If no agent strictly prefers A+y to her own bundle, the second insertion rule applies.
2. If some such agent r is reachable from A+x, shift this path, give A+y to r, and temporarily remove x. Everyone weakly improves and every ordinary observer covers deletions from A+y because A+x was a source. E still does not envy A+y. Eliminate cycles. Every agent still weakly prefers her present allocation to A+x. If any bare source reaches E, insert x there. Otherwise A+y must be a source reaching E, so the second insertion rule with x and y interchanged applies.
3. Otherwise some agent r strictly prefers A+y but is not reachable from A+x. There is a bare source B with a path to r. This path is vertex-disjoint from the path from A+x to E, since any common vertex would make r reachable from A+x. If E would not envy B+y, give y directly to the owner of B. Otherwise E strictly prefers B+y, hence also B+x, to her current bundle. Shift both paths, giving E the block B+x and r the block A+y. The two endpoints improve, as do the nonterminal vertices on both paths. E did not envy A+y before and is now better off. All ordinary deletion tests hold because A+x and B were sources.

This proves the two-good result without computation. The choice of E’s weak favorite x justifies both comparisons involving the exchange of x and y.

**Stronger variant, also by hand.** The one- and two-good conclusions continue to hold for normalized monotone set valuations under the following assumptions. E can have **any** such valuation, with no consistency required between different old blocks. For ordinary agents i assume only that for every old h and new t,

    v_i(S ∪ {h}) ≥ v_i(S ∪ {t}) whenever S is disjoint from {h,t}.

This replacement condition justifies exactly the same old-item deletion bounds as above. The proof for one good is unchanged. For two goods, choose an unenvied old block A reaching E **before** selecting x. Choose x so that E values A+x at least as much as A+y, and use this A for the first insertion. A+x remains the augmented block as a set even if it changes hands. Thus the argument up through Cases 1 and 2 still applies. Only the inference from E envying B+y to E envying B+x may fail in Case 3.

Instead consider the partition replacing A+x by A+y and B by B+x in Case 3. If E strictly prefers B+x to her current allocation, the same two-path shift works. Otherwise let uᵢ be i's own value in the old allocation just after initial cycle removal, before inserting x. Form a bipartite graph on agents and the proposed blocks, making a block acceptable to an agent if its value reaches the following threshold:

* for ordinary i: max(uᵢ, vᵢ(A), vᵢ(B));
* for E: max(u_E, v_E(A+y), v_E(B+x)).

Any perfect matching works. Deletion from an unchanged old block is safe by old EFX₀ and the utility floor. Deletion from a bonus block is covered by A or B for ordinary observers, and E never envies a bonus block.

Every present utility meets its threshold: A+x and B are sources, E covers A+y by our choice and B+x by this case. Therefore we already have a partial matching: retain all assignments except that B's owner gets B+x and the current owner p of A+x is unmatched. A+y is free. Search from p along acceptable blocks, following each occupied block to its matched agent. If the free block is reached, use the alternating path to complete the matching.

Suppose the search fails. It cannot have reached B+x: from its owner, the original envy path to r is traversable since each successor still holds her former block and each predecessor strictly preferred it to her pre-search bundle, which met her threshold. This path is disjoint from p, and r can then reach A+y. Thus neither augmented block is accessible to any reached agent i. For ordinary i we have vᵢ(A)≤uᵢ since A was initially unenvied; also vᵢ(B)≤vᵢ(B+x) by monotonicity. The unacceptability of B+x therefore forces the threshold to equal uᵢ. For E, unacceptability of both augmented blocks likewise forces threshold u_E. Consequently each reached agent accepts her own original block (possibly with a bonus added), and these blocks are distinct. But all blocks reached are occupied by reached agents other than p, fewer than the number of reached agents, a contradiction.

This stronger variant does not assume that E ranks x and y the same way when added to different blocks. Nothing here asserts the corresponding three- or four-bonus claim for arbitrary monotone valuations.

## Stronger bundle-sensitive criterion

Returning to additive valuations, the same proof permits a less restrictive, checkable condition on the original allocation. For each ordinary i write uᵢ for her original own utility. For every **nonempty** old block B set mᵢ(B) to the least value of an item in B to i. Require, for every ordinary i and such B,

    vᵢ(B) − mᵢ(B) + Σ_{t∈T : vᵢ(t)>mᵢ(B)} vᵢ(t) ≤ uᵢ.     (S)

Under the original bottom-layer condition the sum vanishes, so (S) follows from old EFX₀ and monotonicity. Conversely, (S) need not require a bottom layer. If i values at least one attached bonus at most mᵢ(B), the deletion of that bonus dominates deletion of every old item of B. Otherwise, the entire value of all bonuses attached to B appears in the sum, so any old deletion is covered by uᵢ. Every agent in the construction weakly improves. Thus no change to the finite proof is needed.

For the direct one- and two-bonus argument under (S), every unaugmented old block A used in an insertion is unenvied. Every ordinary observer covers A, which suffices for deletion of the bonus, while (S) and the preceding argument handle old deletions. For the exchange and double insertion, the proof already checks every bonus deletion; use (S) the same way.

For example, consider three ordinary observers with respective old bundles {a}, {b}, {c} and a fourth with {d,e,f,g,h,i}. Each ordinary observer gives her own item 10, the other two singletons 4 each, all six items of the fourth bundle 1 each and a new item t value 3. The fourth agent gives each old item 1 and t value 5. The old allocation is EFX₀, and for the ordinary observers the six-item block passes (S) because 6−1+3=8≤10. No agent places t last. Different ordinary observers may have different values; the numerical symmetry here is just for ease of checking.

## Sharpness for block preservation

The one-exception hypothesis cannot be replaced in general by two exceptions, even for one bonus. This is **not** a counterexample to EFX₀. All four agents have strictly positive additive values. Use old blocks A={0,1,2,3}, B={4,5,6}, C={7}, D={8}, originally assigned in that order to agents 0 through 3. Let t=9 be the new good.

| Agent | A (four values) | B (three values) | C | D | t |
|---|---|---|---:|---:|---:|
| 0, 1 | 20,2,2,2 | 22,2,2 | 30 | 30 | 1 |
| 2 | 35,5,5,5 | 40,5,5 | 56 | 5 | 17 |
| 3 | 35,5,5,5 | 40,5,5 | 5 | 56 | 17 |

The old allocation is EFX₀, and agents 0 and 1 both rank t strictly last. Suppose there were a new EFX₀ allocation keeping A, B, C, D intact, even permitting them to merge or be reassigned without regard to individual rationality. No agent can have an empty bundle or receive only t: after one deletion from A (or any larger block containing it) she would still envy. Thus every agent has exactly one old block.

* If t goes with A or B, at least one of agents 2 and 3 receives a different block worth at most 56. Deleting a good worth 5 from the augmented block leaves value 62, a contradiction.
* If t goes with C, neither agent 0 nor agent 1 can receive A or B, since after deleting t the remaining C is worth 30 > 26. Then agent 2 receives A or B and fails the same comparison (56 > 50). The case of D is symmetric.

Splitting B, however, permits the allocation (A ∪ {5,6}, C, {4,t}, D), which passes all EFX₀ tests and makes nobody worse off. For a version without any ties between distinct subsets, replace each entry v(g) by 1024v(g)+2^g. All strict comparisons used in the obstruction survive because the sum of the offsets is 1023. The old allocation's cross-agent deletion tests are strict; the positive example after splitting still passes, as checked in verify_negative.py. This independent script checks all 4^5 possible placements including mergers, both before and after perturbation.

## Why the arbitrary-monotone exception stops at two

The preceding hand-proof variant is sharp as a block-extension guarantee. In verify_no3.py, three agents have additive values and strictly prefer every old good to each of three new goods. Their fourth companion E is monotone but **not additive**. Old blocks are {0,1}, {2,3}, {4,5}, {6}; bonus goods are 7,8,9. The first three rows' singleton values in that order are:

    153 153 136 136 101 101 286 32 26 10
    101 101 121 121 107 107 208 32 18 36
    101 101 125 125 147 147 238  8 32 10

To evaluate E, take the bitmask j of bonuses present (bits 1,2,4 respectively), and look at the old blocks touched by the bundle. If at least two are touched, the value is 100. If none are touched, use the minimum in column j below. With exactly one touched old block use its row, except that with no bonus and an incomplete block use 0.

| Block | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| {0,1} | 3 | 9 | 11 | 27 | 6 | 29 | 17 | 31 |
| {2,3} | 2 | 10 | 8 | 25 | 14 | 24 | 23 | 28 |
| {4,5} | 1 | 13 | 15 | 19 | 12 | 18 | 16 | 30 |
| {6} | 0 | 7 | 5 | 22 | 4 | 21 | 20 | 26 |

The checker verifies normalization, monotonicity, the bottom cut and the initial EFX₀ inequalities directly. Exhausting the 4^7 assignments of the four old blocks and three bonuses shows that **no** EFX₀ allocation keeps the blocks intact, even without a utility floor. Splitting {4,5} gives, in agent order, ({0,1,7}, {2,3,8}, {4,6}, {5,9}), which is EFX₀ and loses no utility. The checker repeats all tests after replacing v(S) by 1024v(S)+Σ_{g∈S}2^g, making all subset values distinct and all inclusions strict. This example does not conflict with the three-bonus positive computation, where E is additive.

## Why one cannot freeze an intermediate state

Even when **everyone** agrees the three new goods belong to the lowest tier, a partial EFX₀ allocation of two of them can be a dead end for improvement. Label four old goods 0–3, initially assigned as singletons to their namesakes, and the new goods 4–6. The valuations by row are:

    100  20 110  20   4  1  1
     20 100  20 110   1  4  1
     70  85 100  20   1  1 20
     85  70  20 100   1  1 20

Giving 4 to agent 0 and 5 to agent 1 yields an EFX₀ partial state with utilities (104,104,100,100). No complete EFX₀ allocation dominates those utilities, even weakly. Indeed every agent needs one old good, since none can reach her threshold with bonuses alone. Agents 2 and 3 must keep their own old goods: their only possible alternative old label is 1 or 0 respectively, in which case they also need good 6. Both cannot use it, and if only one switches, one of agents 0 and 1 would have to hold a nonviable old good. For instance, if agent 2 takes 1 and 3 keeps 3, agent 1 can reach 104 with neither 0 nor 2. The remaining agents thus also retain their old goods, and they need 4 and 5 respectively to reach their thresholds. Giving 6 to either 0 or 1 fails a deletion test for agent 3 or 2 respectively (85+20>100); giving it to agent 2 or 3 fails for agent 0 or 1 (110>104). In contrast, from the original allocation, sending 4 and 5 to agent 0 and 6 to agent 1 gives complete EFX₀ with utilities (105,101,100,100). This is why the extension theorem protects the **initial** utilities, not every intermediate choice. verify_partial.py checks all 32,000 partial and complete placements with all old goods allocated.

## Provenance and dependencies

The insertion proofs, finite encoding, trimmed certificates and checking scripts here are a local computational investigation, not a claim of publication priority. The external mathematical inputs are only needed for the following comparisons and corollaries, **not** for the block extension itself.

* Eyad Alkassar, Mahmoud Fouz and Kurt Mehlhorn, [Complete EFX Allocations Exist for Four Additive Agents and Up to Nine Goods, Theorem 1](https://arxiv.org/html/2608.08590v1) (9 Aug 2026). Used for the nine-old-good existence step. We did not rerun that work's proof corpus.
* Guanyu Cui, Zihe Wang and Zhewei Wei, [The Exact Threshold for EFX with Monotone Valuations, Theorem 1.1](https://arxiv.org/html/2612.20620v1) (13 Dec 2026). Their Eq. (1) tests every deletion. This supplies EFX₀ up to n+4 goods. Together with our two-good variant it also gives **n+6 goods for any n** when a pair of new goods satisfies the ordinary replacement condition for n−1 observers; the last observer may be any normalized monotone valuation.
* Evangelos Markakis and Christodoulos Santorinaios, [Improved EFX Approximation Guarantees under Ordinal-based Assumptions, Theorem 4.3](https://www.ifaamas.org/Proceedings/aamas2023/pdfs/p591.pdf), AAMAS 2023, common tiers of size at most three, cancelable valuations. The common-tier assumption and valuation class differ from the present ones.
* AFTD, [Extension of Complete EFX Allocations by Two Universally Small Goods with Arbitrary Internal Ranking While Preserving Bundles](https://rainwangphy.github.io/aftd-platform/blog/2026-11-01-op-7/) (1 Nov 2026). A Lean formalization for arbitrary n and universal agreement on the cut. Our proofs are not Lean formalizations.

No third-party paper text, code, solver binary, external theorem certificate or software dependency is vendored here. The code in this directory was written for this investigation. Its distribution terms follow the enclosing repository if specified; this note does not impose a new license. Regeneration imports [PySAT](https://github.com/pysathq/pysat) (python-sat 1.9.dev27; package metadata: MIT) which supplies a Glucose 4 backend; dependencies and bundled solvers retain their own terms. Checking the supplied or regenerated RUP certificates requires only the Python standard library.

## Reference run and resources

| k | Variables | Axioms | Raw additions | Checked additions | Compressed RUP bytes |
|---:|---:|---:|---:|---:|---:|
| 1 | 77 | 552 | 155 | 19 | 237 |
| 2 | 233 | 4,877 | 1,763 | 651 | 14,481 |
| 3 | 701 | 41,234 | 29,029 | 17,045 | 776,504 |
| 4 | 2,105 | 339,479 | 958,397 | 672,786 | 69,941,348 |

Reference platform: Linux, CPython 3.12.16, GCC 14.2.0, GNU gzip 1.13, python-sat 1.9.dev27 with g4. Measured times vary by load. A second k=4 solve and export took 120.19 s at peak 651,060 KiB RSS and reproduced the raw additions byte-for-byte after decompression. Converting that raw proof to hints took approximately 56 minutes in a shared environment, single-threaded. All four RUP checks together took 41.67 s at peak 636,492 KiB RSS. Plan conservatively for 2 GiB RAM, 1 GiB free temporary space and one to two hours for the entire build. The k≤3 certificates reproduced byte-for-byte from the script. The k=4 exact raw proof was generated twice; the deterministic extractor was run once over this raw data. Numeric proof checks, not checksums alone, establish the conclusion.

The SHA256SUMS reference file covers the four compressed proof files. In case of a compression-version difference, compare SHA256SUMS.plain against the uncompressed files with `gzip -dc bonus4.rup.gz | sha256sum` etc.; a different but valid solver proof is possible on other platforms. The C++ helper is built only during regeneration; no compiled or paid tools are required to replay.

## Reproducing the search (not trusted)

The small source-only distribution does **not** include the traces; generate them before calling the positive verifier or its negative controls. The optional full bundle already contains all four certificates. To regenerate, use a separate copy of this directory with Python 3.12, a C++17 compiler, gzip and bash. The following overwrites generated traces **in that copy**. Solver versions may change the trail; any output must pass the independent verifier. In particular a SAT solver's “UNSAT” line does not suffice. Extracting all hints for k=4 can require substantially more time than solving.

```bash
set -euo pipefail
python3 -m venv .venv
.venv/bin/python -m pip install 'python-sat==1.9.dev27'
bash regenerate.sh
sha256sum -c SHA256SUMS
```

bonus.py builds the clauses independently and asks Glucose 4 for a proof. It discards deletion steps; keeping more proved clauses does not invalidate a unit-refutation step. feed.py emits the number of variables and axioms, followed by the axioms and then the candidate additions as zero-terminated integer rows. trim.cpp uses two watched literals, finds a conflict for each proposed addition, records just the implications needed for the conflict, discards additions not needed by the final empty clause, and renumbers references. None of these programs, PySAT, Glucose, or the C++ compiler are used for replay. The trusted computation is reconstruction and checking by verify_bonus.py; the mathematical reduction and its assumptions are essential in addition to this computation.

