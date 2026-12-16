# Three distinct pair-dominant labels, with multiplicities 2+1+1, suffice for EFX₀

## Statement

Let four agents A,B,C,D have nonnegative additive valuations on ten labelled goods M. Their designated goods are x,x,y,z respectively, with x,y,z pairwise distinct. Each row values its designated good at least as highly as every pair of other goods. Then a complete EFX₀ allocation exists.

Write ρᵢ(H) for the maximum value in row i of any single-deletion trim of nonempty H, with no exemption for zero-valued goods. A row accepts her own block if its value covers ρᵢ of every other block.

For the main proof assume strictly positive entries and strict pair dominance. Scale each row so that its designated good has value 1. Each singleton then has value at most 1 in every row. Here X denotes {A,B}, N=M−{x}, and F=M−{x,y,z}.

## Step 1. An envelope gives a solution or a state

Define a synthetic valuation on the nine goods N by

$$
w(H)=\max\{v_A(H),v_B(H)\}.
$$

It is normalized at the empty set and monotone; it need not be additive. Apply [Akrami, Alon, Chaudhury, Garg, Mehlhorn and Mehta, *EFX Allocations: Simplifications and Improvements*, arXiv:2205.07638v2, Theorem 1, p. 3](https://arxiv.org/pdf/2205.07638v2#page=3) to w and the additive rows C,D restricted to N. This three-agent theorem permits two arbitrary monotone valuations and one additive valuation. It gives a complete EFX₀ allocation on N with blocks S for w and Y,Z for C,D. Possible ties are permitted by their Appendix A, Lemma 5: adding an arbitrarily small additive term with distinct binary subset sums to each of the three functions preserves monotonicity and additivity where present, and an EFX allocation for sufficiently small perturbations works for the unperturbed functions. This inner application only obtains inequalities for w,C,D and does not change any original row. No block is empty: its owner would object to a trim of a nonsingleton by strict positivity.

If w(S)≤1, give S to a row i∈X attaining that value, and x alone to the other row j∈X. For every trim H of Y or Z,

$$
v_i(H),\,v_j(H)\le w(H)\le w(S)=v_i(S)\le1=v_j(x).
$$

Also j covers all trims of S by monotonicity and w(S)≤1. Rows C,D retain their comparisons since the only new block is a singleton. This finishes this branch.

If w(S)>1, choose T⊆S inclusion-minimal with w(T)>1. Choose i∈X with vᵢ(T)>1 and let j be the other X row. Then j covers every trim of T at 1 by minimality. C,D with Y,Z are mutually EFX₀, and both cover every trim of T because each such trim is a proper subset of S (this includes T=S). The unused goods S−T can be added back to these two witnesses by the extension fact below. Thus we have obtained the following **state**:

* i holds T⊆N with vᵢ(T)>1;
* j holds x alone and covers every trim of T;
* C,D divide N−T into nonempty blocks, are mutually EFX₀, and each covers all trims of T.

In particular T and the witnesses need not preserve any comparisons from i or j against the newly completed witness blocks.

**Two-agent extension fact.** Two mutually EFX₀ nonempty blocks for additive agents can be extended with any spare goods, allowing reallocation, so both owners weakly improve and are again mutually EFX₀. First try appending all spares to one block, then to the other. If neither works, each owner values the opposite block plus all spares above her own old block. Thus each can cut the full supply into two sides both meeting her own old utility. One cuts to maximize the minimum of her two side values, breaking ties by maximizing the smallest cardinality among minimizing sides. She accepts either side: if a trim of one side beats the other, moving the deleted good to the lower side improves the minimum or its tie-break. A singleton cannot have such a trim, so both sides remain nonempty. The other chooses a favorite, receiving at least half her total by additivity and therefore at least her old utility. This proves the fact.

## Step 2. Any state suffices

First, if some X row values a triple L⊆F above 1, give her L, give the other X row {x,p}, give C the block {y,q,r} and D the block {z,s}, where {p,q,r,s}=F−L. All owners reach 1. All trims are singletons or pairs avoiding the comparing row's designated good: in particular the block containing x has size only two, so a nonowner whose designated good is also x sees at worst the singleton x there. Thus all accept.

Assume henceforth that every F triple is worth at most 1 for both X rows. In a state, if the allocation is not already EFX₀, i or j must object to a trim of a witness block, say Y held by C, with Z the block of D. This naming may exchange C,D and y,z together.

We have |T|≥3 and |Y|≥4 by pair dominance in the objecting X rows. As |N|=9, we have 1≤|Z|≤2. Necessarily z∈Z: if z lay in T or Y, a trim of that block would contain z, so D's witness comparison would imply v_D(Z)≥1. This contradicts strict dominance of z over every pair and singleton outside z.

Let U be an offending single-deletion trim of Y. Its value in the objecting X row exceeds 1. The sets T,U are disjoint, have size at least three each, and have total size at most seven since one label was deleted from Y and Z is nonempty. Neither contains z. A three-element one must contain y by the assumption on F triples. Therefore they cannot both be triples; they must be, in some order,

$$
P=\{y,a,b\},\qquad R\subseteq F,\quad |R|=4.
$$

We have N−(P∪R)={z,p} with p∈F and Z={z}. Each of P,R is valued above 1 by some X row, possibly the same one. D with z covers every trim of R: if R=T this is the state comparison, and if R=U she covered U in full by mutual EFX₀ against Y. Both X rows cover all trims of R at 1 by the assumption on F triples.

* If v_C(R)≥ρ_C(P), assign R to C, P to an X row valuing it above 1, {x,p} to the remaining X row, and {z} to D. Since ρ_C(P)≥v_C(y)=1, C also covers both singleton trims of {x,p}. All others reach 1 and cover the trims of R as just shown, the trims of P by pair dominance, and all singleton or empty trims.
* Otherwise rename a,b so that v_C(a)≥v_C(b). Give R to an X row valuing it above 1, {x,p} to the other X row, {y,a} to C and {z,b} to D. All owners reach 1. Now v_C(y+a)=ρ_C(P)>v_C(R), since y is a favorite singleton. Thus C too covers the trims of R. All remaining trims are singletons.

This proves the state lemma and the theorem under the strict hypotheses.

## Ties and zeros

Given any profile satisfying the weak hypotheses, in each row increase the designated good by 3ε and each other entry by ε. Every row is then strictly positive and satisfies strict pair dominance. The proof above gives a complete allocation for each ε>0. Along a sequence tending to zero, one labelled allocation recurs infinitely often. Passing its finitely many weak EFX₀ inequalities to the limit proves the result for the original profile, including every zero-good deletion. No charged-set pattern or state is required to survive the perturbation. ∎

## Scope

This is a conditional four-agent, ten-good result, not the unrestricted theorem. It makes no assertion that x must always be assigned alone. The envelope step works with arbitrary additive C,D and arbitrary positive v_A(x),v_B(x) after normalization; the pair-dominance conditions enter the resolution of states in Step 2.
