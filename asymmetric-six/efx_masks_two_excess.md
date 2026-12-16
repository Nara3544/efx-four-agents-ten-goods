## Corollary: a sharp two-excess eligibility test

Fix four candidate anchors and six residual goods. For agent i and a candidate anchor q, list the three numbers

    max(0, vᵢ(p) − vᵢ(q))   for p an anchor other than q

in weakly decreasing order e₁ ≥ e₂ ≥ e₃. Call q eligible for i if vᵢ(q) is at least the largest residual singleton in that row and e₁ + e₂ ≤ mᵢ, the smallest residual singleton.

If there is a perfect matching of eligible anchors, then there is a complete EFX₀ allocation with each agent receiving one **eligible** anchor. In particular, when only one anchor is preferred, the tolerated gap can be the full residual minimum.

Choose a matching maximizing the sum of own values among eligible matchings. A directed cycle of strict anchor envy would allow a rotation strictly improving every participant. This preserves eligibility: raising the own anchor value only decreases each positive excess, as seen by including the own anchor as a fourth zero in the list. Thus the strict deficit graph is acyclic. For mᵢ > 0, choose βᵢⱼ to be the positive part of the actual deficit divided by mᵢ. For mᵢ = 0 all deficits are nonpositive, so set those weights to zero. Each pair of outgoing weights has sum at most one, so in particular all comparable-target caps hold. The weighted theorem extends this eligible matching.

The factor one is sharp if the sum bound is relaxed to αmᵢ with α > 1 while requiring final eligibility. In the [uniform threshold proof](efx_masks_half.md) take the affine transitive-triangle obstruction at β = min(α/2,1) and lower unmarked rival anchors below the row maximum by η = t/2, where t = 2β − 1 > 0. The own anchors meet the relaxed test: row 0 has two excesses βm₀ and all other rows have at most one. No unmarked rival is eligible. The marked arcs form a DAG, so a perfect eligible matching must be the diagonal, since any other permutation would have a nontrivial cycle of marked arcs. Every residual allocation still has a strict failure: its margin is at least t before the discount and at least t/2 afterward. This is not an obstruction when the final anchors may be ineligible.
