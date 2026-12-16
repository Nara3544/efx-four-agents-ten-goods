# A common pair-dominant good for two rows suffices for complete EFX₀ on ten goods

## Statement

Consider four agents A,B,C,D with nonnegative additive valuations on ten labelled goods M. Assume for each i∈{A,B} that vᵢ(x)≥vᵢ(P) for all pairs P not containing the designated good x. There is no assumption on C,D except nonnegative additivity. Then there exists a complete EFX₀ allocation. The conclusion need not give x alone.

For the main proof take strictly positive values and strict pair dominance in A,B. Scale each of A,B to value x at 1. These two are the **capped** rows. Set N=M−{x}. For a nonempty set H write ρᵢ(H) for the maximum value in row i of a single-deletion trim of H. Write H+e for H∪{e} when e is a new label.

## Two-agent fact

For two additive agents, if each can individually split a supply into two nonempty sides both meeting her own target, the supply can be allocated in mutually EFX₀ nonempty blocks meeting both targets. One cuts to maximize the lesser side value in her row, breaking ties by maximizing the smallest cardinality among the sides that attain the minimum. If a trim of one side beats the other side, transferring the deleted good to the lower side improves either the minimum or the tie-break. The transfer preserves nonemptiness as the offending trim has positive value. Thus the cutter accepts both sides. The other chooses a favorite, receiving at least half her total by additivity and hence at least her target.

In particular, a mutual EFX₀ allocation between two agents on nonempty blocks can be extended with any spare goods while weakly improving both owners, allowing reallocation. First try appending all spares to one block, then to the other. If neither works, each row values the opposite block plus the spares above its own old utility. Each therefore has an individual cut into two sides meeting her old utility, so the fact applies.

## 1. States and initialization

A state for A consists of T⊆N worth more than 1 to A, such that B covers all trims of T at 1, and C,D have disjoint nonempty witness blocks in N−T that are mutually EFX₀ and cover every trim of T in their own rows. By the two-agent fact these witnesses can always be completed on N−T while retaining the comparisons. No comparisons by A,B against witness blocks are required for a state.

Apply [Akrami et al., *EFX Allocations: Simplifications and Improvements*, arXiv:2205.07638v2, Theorem 1, p. 3](https://arxiv.org/pdf/2205.07638v2#page=3) to three rows on N: the monotone synthetic row w(H)=max{v_A(H),v_B(H)} and the two additive rows C,D. The theorem permits two arbitrary monotone valuations and one additive valuation. It provides a complete three-agent EFX₀ allocation with blocks S for w and Y,Z for C,D. Ties are permitted by Appendix A, Lemma 5, or by arbitrarily small additive binary perturbations of these three valuations followed by passage to a constant-allocation subsequence. Strict positivity makes all blocks nonempty.

If w(S)≤1, give S to a capped row attaining w(S), and {x} to the other. For every trim H of Y,Z both capped rows assign value at most w(H)≤w(S), and the x holder covers all trims of S by monotonicity. Thus the allocation is complete EFX₀.

Otherwise choose T⊆S inclusion-minimal with w(T)>1. After possibly renaming A,B, let A be a row with v_A(T)>1. By minimality B covers all trims of T at 1. Every trim of T is a proper subset of S, so C,D retain their witness comparisons. This gives a state.

Fix this A and maximize v_A(T) over its states. Complete the witnesses of this maximum, writing Y,Z for the blocks of C,D. Try T for A and x alone for B. If this fails, A or B must object to a trim of Y or Z, say Y. Since |T|≥3 and |Y|≥4 by pair dominance, the only possible sizes (|T|,|Y|,|Z|) are (3,4,2), (3,5,1), (4,4,1).

Choose a proper subset U⊊Y inclusion-minimal with
$$
v_A(U)>v_A(T)\quad\text{or}\quad v_B(U)>1.
$$
Then |U|≥3, |T|+|U|≤7, ρ_A(U)≤v_A(T), and ρ_B(U)≤1. Put F=N−(T∪U); it has size two or three. D with Z⊆F covers all trims of T and all of U. We next establish two static lemmas used twice below.

## 2. Static distinct-claimant lemmas

In both lemmas, write a disjoint partition N=S⊔R⊔F with |S|,|R|≥3 and |S|+|R|≤7. Assume v_A(S)>1, v_B(R)>1, and
$$
v_D(F)\ge\max\{\rho_D(S),\rho_D(R)\}.
$$
Here the outsider with this property may be either C or D after renaming.

### 2a. A triple and a four-set

When |S|+|R|=7, assume also ρ_B(S),ρ_B(R)≤1, and ρ_A(R)≤v_A(S). We allow ρ_A(R)>1 or ρ_A(S)>1. If ρ_A(S)>1, S must be a four-set and we can shrink it to an A-charged triple retaining value above 1 and add the omitted label to F. D's witness comparisons are preserved and Lemma 2b below applies. So assume ρ_A(S)≤1.

First let C choose a favorite of S,R, with D keeping F. Give the remaining one of S,R to its designated capped owner, the other getting {x}, except that if R remains and ρ_A(R)>1, give R to A and {x} to B. This works in every case for the capped rows, since F has only two goods, the x holder covers the relevant trims, and whichever row receives an S or R reaches 1 and covers the other block's trims. Thus failure implies ρ_C(F)>max(v_C(S),v_C(R))=:m_C. Now C can keep F and D choose. Failure likewise gives ρ_D(F)>m_D, where m_D=max(v_D(S),v_D(R)).

Let H=F∪{x}. In row k=C,D mark as acceptable each singleton in H worth at least m_k. Each row has a marked singleton in F. If two distinct marked singletons can be given to C,D, give them those singletons and extend with the remaining label by the two-agent fact. The two resulting blocks have at most two goods each and still cover S,R in full. A,B keep S,R, reaching 1 and covering each other's trims as assumed.

Otherwise both rows mark only one and the same singleton a∈F. Write F={a,b}. Assign C the singleton a and let D take a favorite of S,R. Assign the remaining block and {x,b} to A,B by the same rule as in the first trial for S,R and {x}. This works for both capped rows since {x,b} reaches 1 in each row and exposes only singleton trims. In row D the unmarked x,b are worth less than m_D. In row C they are below m_C which is covered by a. This proves the lemma.

### 2b. Two triples

Use the names T,U for S,R respectively in this lemma.

Let m_k=max(v_k(T),v_k(U)) for k=C,D. First let C choose a favorite of T,U, have D keep F, and give x to the displaced capped row, the other retaining its designated triple. If this fails then ρ_C(F)>m_C. Hence C may keep F while D chooses. Failure in both trials gives ρ_k(F)>m_k for both outsider rows.

Put H=F∪{x}. If v_k(x)≥ρ_k(F) for either k, give that row x and the other F, keeping the designated triples for A,B. Both outsiders then accept. Otherwise each k values its favorite pair in F above both x and m_k. If one outsider values all singletons in H at most m_k, give it a favorite of T,U and let the other take a favorite pair in F, with the spare good of F appended to x for the displaced capped owner. The favorite-pair owner covers x, the spare singleton and T,U in full. The chooser covers all singletons in H and the other triple. Each capped owner reaches 1 and sees only residual pairs or singletons. This works.

Therefore each outsider has a highest singleton h_k in H worth more than m_k. If their choices can be distinct, divide H into two pairs giving each its own highest singleton. With A,B keeping T,U everyone accepts. Hence there must be a common unique highest singleton h, exceeding m_k in each row. If h=x, the two favorite pairs in F both beat h since v_k(x)<ρ_k(F). Give one such pair to its row and the complement with h to the other. More generally, if either row values any pair of H−h at least as highly as h, give such a pair to that row and its complement to the other. Both reach h in their own rows and accept. Therefore h∈F and every pair in H−h falls below h in both outsider rows.

### Constrained optimization and the escape for a high outsider triple

Among disjoint triples S,R⊆N−h satisfying
$$
v_A(S)>1,\quad v_B(R)>1,\quad v_k(S),v_k(R)\le v_k(h)\quad(k=C,D)
$$
maximize v_A(S)+v_B(R). This is feasible by T,U. Let the remaining labels be x,h,p,q. Note that h is a favorite singleton for each outsider among **all ten goods**, not just H: it dominated both T,U in full and all H singletons. If either outsider values any pair of {x,p,q} at least h, allocate that pair to it and the complement in {x,h,p,q} to the other while keeping S,R. So assume no such pair exists.

We claim we may also assume **every triple contained in one of S+p, S+q, R+p, R+q is worth at most h to both outsiders.** Suppose otherwise, say a triple V=(S−r)+p has v_C(V)>v_C(h). Let S={t,u,r} where v_D(t)≥v_D(u). Try C:V, D:h+q, A:x+r, B:R. All but D accept (in particular C covers all singleton trims and R in full). D can fail only if v_D(t+p)>v_D(h+q), since D covers t+u as a subset of S. If also v_D(t+p)>v_D(h+r), instead give D:t+p, C:h+q+r, A:x+u, B:R. D covers all trims of the new C block since h dominates q,r and thus the maximum trim is h plus D's favorite of q,r. Every required singleton and R trim is covered by both outsiders, and the capped rows reach 1 facing only residual pairs or singleton trims. If v_D(t+p)≤v_D(h+r), use D:h+r, C:V, A:x+q, B:R. This covers D's objection and again all other comparisons hold. This proves the claim as an early exit. Relabel S,R, p,q and C,D as appropriate.

### The final menus

The constrained optimum now permits all of the one-spare replacement and simultaneous two-triple improvements used below. In particular ρ_A(S+e)=v_A(S), ρ_B(R+e)=v_B(R) for either spare e=p,q; otherwise a better triple would still be feasible by the preceding early exit.

Give h alone to D and let C choose among S,R,x+p+q; A,B retain their designated triples if available and otherwise take the x-block. D accepts since h covers S,R and every pair of {x,p,q}. Thus this works if A,B each cover the x-block's trims at their own designated utility.

Call a capped row weak if its designated triple does not cover the x-block trims. Suppose B is weak, naming q to be B's preferred spare, so v_B(x+q)>v_B(R)=ρ_B(R+p). If v_A(S)≥ρ_A(R+p), let D keep h and C choose among S,R+p,x+q. If C takes x+q give A S and B R+p; if C takes R+p give A S and B x+q. If C takes S give A x+q if this covers ρ_A(R+p), and A R+p otherwise; B receives the remaining block. In that last alternative v_A(R+p)>v_A(x+q)≥1. All capped owners reach 1 and every nonowner of R+p covers its trims, including D by the early exit.

Suppose v_A(S)<ρ_A(R+p). If A is not weak, every triple in R+p containing p is worth at most v_A(x+p)≤v_A(S), hence v_A(R)>v_A(S). Then v_B(R)≥ρ_B(S+p); otherwise A taking R and B a maximizing triple of S+p would simultaneously improve. Now D keeps h and C chooses among S+p,R,x+q. If C takes x+q give A S+p and B R; if C takes S+p give A R and B x+q; if C takes R give A S+p and B x+q. These assignments work since v_A(R)>v_A(S)=ρ_A(S+p), and v_B(x+q)>v_B(R)≥ρ_B(S+p), with D's trim comparisons again ensured by the early exits.

Finally, if both rows are weak, orient the menus in each direction. Failure gives v_A(S)<ρ_A(R+p_B) and v_B(R)<ρ_B(S+p_A), where p_i is a less valuable spare for row i. The improving triples can be disjoint: if both use the same spare, replace that spare in one of them by the other, weakly improving its value in the receiving row. Both new triples remain eligible by the early exit and both utility values strictly increase, contradicting maximality. This finishes the 3+3 witnessed distinct-claimants lemma. ∎

## 3. An improvement or a solution

Return to the maximum state from Section 1. If v_B(U)>1, then Section 2 applies with S=T,R=U: the trim hypotheses for B follow from the state and minimality of U, those for A from the choice of U, and the D comparison from Z⊆F. Thus assume v_B(U)≤1. Then
$$
v_A(U)>v_A(T)>1,\qquad v_A(T)\ge\rho_A(U),\qquad
1\ge\max\{\rho_B(T),\rho_B(U)\}.
$$

Give {x} to B, F to D, let C take a favorite of T,U, and give the other of T,U to A. Both capped owners accept since F has at most three goods outside x, and A can take either T or U against the other. D accepts by the witness comparisons. Failure forces ρ_C(F)>max(v_C(T),v_C(U)). Hence C may instead receive F and D choose. Unless solved this yields
$$
\rho_k(F)>\max\{v_k(T),v_k(U)\}\quad(k=C,D). \tag{1}
$$

For each e∈F set L=T+e and Q=F−e, with Q of size one or two.

**Case I.** For some e and some outsider k,
$$
v_k(Q)\ge\max\{\rho_k(L),\rho_k(U)\}.
$$
Write l for the other outsider. Let l choose a favorite R of L,U.

* If v_l(R)≥ρ_l(Q), give l the block R and k the block Q.
* Otherwise |Q|=2. Assign l a most valuable singleton q∈Q worth ρ_l(Q)>max(v_l(L),v_l(U)), and give k her favorite R of L,U. One good may remain unused.

In either case let P be the remaining block of L,U. The two outsiders are mutually EFX₀ and cover every trim of P: the favorite holder covers P in full, while the other holder covers all trims of both L,U by the hypothesis or the singleton choice. If B covers ρ_B(P) at 1, we have a better state for A since P is U or the strict superset T+e with positive added value. This contradicts maximality.

Otherwise P=L because B covers the trims of U. Pick W⊊L inclusion-minimal among sets valued above v_A(T) in row A or above 1 in row B; one exists since B objects to a trim. If v_A(W)>v_A(T), then W gives an improved state: B covers its trims by minimality, and both outsider witnesses keep their comparisons since W⊆L=P. Otherwise v_B(W)>1 and v_A(W)≤v_A(T). Apply Section 2 with S=U, R=W. Indeed ρ_B(U),ρ_B(W)≤1, and ρ_A(W)≤v_A(T)<v_A(U). The small outsider block Q or {q} covers the trims of both U and L, hence of W, and lies in the new leftover N−(U∪W). The latter has at least two labels since the small block is nonempty and W⊊L. Thus |U|+|W|≤7, and both have at least three goods by the capped rows' thresholds. This yields a complete EFX₀ allocation.

**Case II.** No outsider and e satisfy Case I. For each k=C,D choose e least valuable to that row in F. Then
$$
v_k(Q)=\rho_k(F)>\max\{v_k(T),v_k(U)\}.
$$
Since Case I fails, ρ_k(L)>v_k(Q). Therefore L,Q are a personal cut of N−U into two sides both exceeding v_k(U) in that row. Apply the two-agent fact to C,D with the respective targets v_k(U), obtaining mutually EFX₀ witnesses for U. B covers every trim of U, so this is a state with strictly higher value for A, again a contradiction. This ends the strict proof.

## 4. Weak inequalities and zeroes

Increase x by 3ε and each other good by ε in the two capped rows, and increase all goods by ε in the other two rows. The perturbed values are strictly positive and strict pair dominance holds for every ε>0. For a sequence tending to zero, one fixed labelled allocation found above occurs infinitely often. Pass all the finitely many EFX₀ comparisons for that allocation to the limit, including comparisons deleting zero-valued goods. This proves the stated theorem. ∎

## Scope

This is conditional on two designated rows sharing a pair-dominating good. The last two rows need not have any pair-dominating good. We do not infer existence for unrestricted four-agent ten-good profiles.
