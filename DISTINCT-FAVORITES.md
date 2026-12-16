# Matching favorite singletons lift EFX₀ without a pair cap

## Statement and proof

Let M be any set of indivisible goods and let the rows be arbitrary nonnegative additive valuations. Suppose distinct labels pᵢ can be assigned to all n agents so that pᵢ is a favorite singleton in row i, ties allowed. Write R=M−{pᵢ:i∈[n]}. If the restriction to R has a complete EFX₀ allocation B=(Bᵢ), then Xᵢ=Bᵢ+pᵢ is a complete EFX₀ allocation of M in which each agent receives a favorite good.

Fix i≠j and a deletion from Xⱼ.
* If the deleted good is b∈Bⱼ, then Bᵢ covers Bⱼ−b in row i by residual EFX₀, and pᵢ weakly dominates pⱼ in row i. Adding both inequalities gives vᵢ(Xᵢ)≥vᵢ(Xⱼ−b).
* If the deleted good is pⱼ and Bⱼ is empty, monotonicity suffices. Otherwise choose any b∈Bⱼ. The residual EFX₀ inequality vᵢ(Bᵢ)≥vᵢ(Bⱼ−b), together with vᵢ(pᵢ)≥vᵢ(b), gives vᵢ(Xᵢ)≥vᵢ(Bⱼ)=vᵢ(Xⱼ−pⱼ).
There are no further cases. The proof uses neither positivity nor distinct amounts and works with every deletion of a zero-valued good.

In particular four agents through **13 goods** admit complete EFX₀ whenever the favorites admit a system of distinct representatives: remove the four favorites, then apply [Alkassar–Fouz–Mehlhorn, Theorem 1](https://arxiv.org/html/2608.08590v1#Thmtheorem1) to at most nine residual goods. For the ten-good branch only the ≤6 residual-goods result is necessary; [Mahara, Extension of additive valuations to general valuations on the existence of EFX](https://arxiv.org/abs/2107.09901) gives m≤n+3, as cited in the same source. Empty bundles in the residual allocation are permissible. This is not the unrestricted four-agent ten-good theorem.

“Four distinct favorites” means a perfect matching in the bipartite graph of rows and maximizing labels. It includes but does not require four distinct **unique** favorites. In absence of a perfect matching, no selection of shared labels evades this hypothesis.

## Relaxation useful for future work

A prescribed addition pᵢ need not be a global favorite: fixing residual allocation B, it suffices for each i to dominate all pⱼ in her row and, for each nonempty rival Bⱼ, to cover at least one label in Bⱼ. Thus it is sufficient that pᵢ dominates the other chosen additions and the least valuable item in each nonempty residual rival block. No weaker condition is claimed as necessary.

## Context and limits

The cited nine-good paper’s Lemma 5 treats four distinct favorite goods by a different specific draft on the five residual goods at m=9. Neither that section nor its Appendix A states the above general lifting implication. AAMAS 2023, [Improved EFX Approximation Guarantees under Ordinal-based Assumptions](https://www.ifaamas.org/Proceedings/aamas2023/pdfs/p591.pdf), Corollary 3.6 studies the same favorite assumption but gives a 2/3 guarantee for general sizes, and its Theorem 4.5 uses full disjoint favorite tiers. The elementary lifting implication here is a clean reduction; no originality or priority claim is made. If one uses only [Cui–Wang–Wei, Theorem 1.1](https://arxiv.org/html/2612.20620v1), the same reduction works with additive rows up to 12 goods, with a hand-proof existence input and a separate formalization of that input.
