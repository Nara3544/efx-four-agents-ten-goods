# Adaptive menu with only one fully regular row (four agents, ten goods)

## Theorem

Let $n\ge3$ and let $3n-2$ goods be allocated among $n$ agents. Two agents, $C$ and $D$, have arbitrary nonnegative normalized monotone valuations. There are $n-3$ regular agents, each with any such valuation satisfying $v(B)\ge v(P)$ for every **disjoint** triple $B$ and pair $P$ (the regular agents need not be additive). The remaining agent $S$ is additive and nonnegative, with largest singleton value $H$ and smallest singleton value $L$ satisfying $H\le2L$. Then a complete EFX₀ allocation exists. In fact, construct a menu without consulting $D$, who only picks a favorite offered bundle. No positivity, common rankings, or strict tie-breaking is required. The bundle sizes are $(2,2,3,\dots,3)$ or $(1,3,\dots,3)$.

For $n=4$, only one fully regular row is needed, one other row is softened, and two arbitrary monotone rows are allowed. For $n=3$, no fully regular row is needed. The proof also shows that in the exceptional singleton branch $S$ can select any remaining triple after $C$ chooses, so neither agent sacrifices EFX₀.

## Proof

Use the good-pair menu of [PAIRS.md](https://github.com/Nara3544/efx-four-agents-ten-goods/blob/main/PAIRS.md), with two adjustments to the partition of triples. A pair $Y$ is *good* if there is a disjoint pair $R$ with
$$
v_C(R)\ge\max_{g\in Y}v_C(\{g\}).
$$
Two disjoint pairs $Y,R$ cannot both be bad. Otherwise monotonicity and badness of $Y$ give $v_C(Y)>v_C(R)$, and badness of $R$ gives the reverse. Good pairs exist. If a good $z$ belongs to no good pair, every pair avoiding $z$ is good: take a bad pair $\{z,h\}$ disjoint from it. Thus at most one such $z$ exists. Offer all good pairs to $D$, and the singleton $\{z\}$ if there is one.

When $D$ selects a good pair $Y$, let $C$ take a favorite pair $R$ disjoint from $Y$, then $S$ a favorite triple disjoint from $Y\cup R$. Partition the remaining goods into arbitrary triples for the regular agents. Agent $C$ covers every rival triple's pair-trim (maximality of $R$) and covers both singleton trims of $Y$ (goodness). Agent $S$ covers every other triple's pair-trims by maximality of its own triple and monotonicity, since each such pair extends to a triple in $M\setminus(Y\cup R)$. Its own triple's value is at least $3L\ge H$, covering the singleton trims of $R$ and $Y$. Every pair-trim of a known triple is itself good, witnessed by $R$, and the singleton trims of $R$ are covered by definition of the menu.

When $D$ selects the exceptional singleton, partition $M\setminus\{z\}$ into $n-1$ triples so that the ascending sorted vector of their $S$-sums is lexicographically maximum. In such a cut the largest and smallest sum differ by at most $H-L$. Otherwise take $x$ in a largest triple and $y$ in a smallest triple with $v_S(x)>v_S(y)$; such a pair exists because the triples have equal cardinality and unequal sums. Write $a<b$ for the two old sums and $d=v_S(x)-v_S(y)$. Exchanging gives sums $a+d$ and $b-d$ with $0<d\le H-L<b-a$, so both lie strictly between $a$ and $b$. The multiplicity of the old minimum drops and no lower sum appears, contradicting leximin maximality. Now $H-L\le L$, so any triple's one-good trim is worth at most its full sum minus $L$, no greater than the least triple sum. Thus every triple is EFX₀ for $S$ relative to the whole cut. Let $C$ choose a favorite triple and give $S$ any remaining triple; other triples go to regular agents. Agent $C$ is EFX₀ by monotonicity, and the rival singleton's only trim is empty. All known triple trims avoid $z$ and are good pairs.

In both branches every regular holder gets a triple and covers all rival pair trims by definition. Rival singleton trims extend to disjoint pairs (there are $3n-5\ge4$ labels outside its own triple), so those and the empty trim are covered too. Finally all known-owner trims are contained in actual menu offers. Thus $D$'s chosen favorite covers each trim by monotonicity, for any ties, completing the proof. If $L=0$, then $H=0$ and all $S$-comparisons are ties; the argument still applies. All deletion statements quantify over every good.

## Scope and relation to existing results

The public [two-regular theorem](https://github.com/Nara3544/efx-four-agents-ten-goods/blob/main/PAIRS.md) already allows two arbitrary monotone agents, even with nonadditive regular agents, if all $n-2$ remaining rows pass triple–pair. This theorem allows one of those $n-2$ rows to fail that test: e.g. $(1,1,1,1,1,1,1,1,2,2)$ has $H=2L$ but minimum triple $3<4$, the largest pair value. $H\le2L$ is not necessary for full regularity, so this is an additional chamber and can be stated as a disjunction with the existing theorem. The joint all-additive specialization is **already covered** for four agents by the published [one-regular result](https://github.com/Nara3544/efx-four-agents-ten-goods/blob/main/one-regular/ONE_REGULAR.md); the new observer scope is arbitrary monotone for two agents, not more general additive rows. No external priority or unrestricted EFX₀ claim.

## Additional, independently sufficient sorted-batch row test

One can replace $H\le2L$ by the following two inequalities. Write $Q=3n-2$, $r=n-1$, and sort the softened row's nonnegative singleton values as $a_1\le\cdots\le a_Q$. Since $n\ge3$, $Q\ge7$, so all indices below exist. Require
$$
  \Delta=\max_{1\le i\le Q-r}(a_{i+r}-a_i)\le a_1,
  \qquad
  a_{Q-6}+a_{Q-5}+a_{Q-4}\ge a_Q.
$$
The second inequality handles the good-pair branch: after removing four labels for the two pairs, the ascending residual values $b_1,\ldots,b_{Q-4}$ satisfy $b_i\ge a_i$ for every index $i$. The three largest residual values are $b_{Q-6},b_{Q-5},b_{Q-4}$, so the favorite available triple covers every singleton. It covers all other triple trims by the same maximality argument as above.

For the exceptional singleton branch, delete the singleton $z$ and split the ascending list of remaining values into three successive batches of $r$ entries. Each batch has span at most $\Delta$: its $r$ entries occupied a consecutive run except possibly for the removed label, so its endpoint indices differ by at most $r$. Any two original indices differing by at most $r$ lie in a run of $r+1$ original entries, so monotonicity gives the claimed bound.

Build the $r$ triples by first giving each one entry of the first batch, and for each of the next two batches pairing the lowest current partial sum with the largest new item, second lowest with second largest, and so on. Pairwise, two old sums differ by some $d\ge0$ and their oppositely ordered new items by some $e\ge0$, so the new signed difference is $d-e$ and its absolute value is at most $\max(d,e)$. Thus the spread never exceeds the larger of the earlier spread and the batch's span. The final triple sums have spread at most $\Delta\le a_1$; each removed good has value at least $a_1$, so every such triple covers every one-good deletion of every other triple. Then $C$ can select its favorite triple, $S$ any remaining one, and the good-pair menu proof applies unchanged. This works with ties and zeros: if $a_1=0$ and $\Delta\le a_1$, monotonicity and equality at both ends of all consecutive runs of $r+1$ entries imply the whole row is zero. Only weak inequalities are needed.

This test can cover larger ranges than the ratio criterion: for $n=4$, sorted values $(1,1,1,1.5,1.5,1.5,1.6,2,2,2.5)$ have $\Delta=0.9\le1$, $a_4+a_5+a_6=4.5\ge2.5$, but $H=2.5>2L$ and minimum triple $3$ is below maximum pair $4.5$. Keep the original ratio criterion as a separate sufficient condition, not a premise of this test.
