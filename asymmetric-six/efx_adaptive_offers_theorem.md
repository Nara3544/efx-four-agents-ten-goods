# Offer-level reformulation of closure for a monotone fourth agent

The plan-level closed-family equivalence and the integer monotone rank witness are already proved in [the project’s earlier offer criterion](https://github.com/Nara3544/efx-four-agents-ten-goods/blob/main/five-types/OFFER_LEMMA.md). This note restates that criterion at the level of distinct offered blocks, retaining only the requirement alternatives for each block. It is a computational refinement and direct comparison with the narrower prepared-plan menus, not a new priority or first equivalence claim. A nonempty fixed point corresponds to a plan-level closed family by choosing one supported response per surviving offer, and projection of any closed plan family gives a supported offer family. In fact projections of plan-level sets agree round by round with the offer-level pruning rule below. It does not establish unrestricted EFX₀. Fix any instance on a finite ground set of goods, with the first n−1 agents' **known** nonnegative monotone valuations fixed. In the main application n=4, m=10, and those three rows are additive. The final agent may have any nonnegative normalized monotone valuation and is not queried except to choose a favorite.

A response for an offered block B is a complete allocation with B assigned to the final agent, in which every known owner is already EFX₀ against all blocks, including B. For a fixed response p, let D(p) be the family of all one-good trims of every known owner's block. Write E for every B admitting at least one response, and for a family U of offers write ↓U={T:T⊆B for some B∈U}. Empty blocks and empty trims are allowed; positivity of the three known rows only excludes their own empty bundles. For a universal-existence claim it is nevertheless harmless to restrict all blocks to nonempty: perturb the chooser by adding ε|S| to its subset utility and take a constant-allocation subsequence as ε→0, assuming the known rows are strictly positive. The equivalence itself does not need that restriction.

Begin U₀=E and repeatedly delete unsupported offers by the rule

    U_(t+1) = {B∈U_t : some response p for B has D(p)⊆↓U_t}.

There are only finitely many distinct offers, so the process stabilizes at U*. It is the greatest family that supports some response for each member. When U* is nonempty, offer all its members (or only its inclusion-maximal members, which have the same downward closure). Let the final agent choose a favorite among actual offered blocks. For that specific B choose a response whose trims are supported under U*. The known owners pass by construction. Every rival trim lies below one of the actual offers, so monotonicity and the chooser's preference for B prove its EFX₀ comparisons. No particular tie breaking is required. This generalizes prepared-plan closure: one need not let the chooser select every non-cutter block from a single cut; alternative responses to different offers may use wholly different partitions and known ownerships.

**Converse (actual normalized monotone witness).** If E is empty, no possible chooser valuation can give EFX₀, since any such allocation would already satisfy all known rows. Otherwise suppose U* is empty and let R≥1 be the first round with U_R empty. For any subset T of goods define

    τ(T) = min{t∈{0,...,R}: T∉↓U_t},
    w(T) = R−τ(T).

Because ↓U_t is downward-closed, T⊆S implies τ(T)≥τ(S), so w(T)≤w(S). Also τ(∅)=R, since U_t is nonempty for every t<R; thus w(∅)=0. All values are nonnegative integers ≤R. For every possible EFX₀ candidate, its chooser block B must belong to E. Suppose B∈U_t∖U_(t+1). Since B∈↓U_t, τ(B)≥t+1. For *every* response p with that B, at least one trim T∈D(p) lies outside ↓U_t by the removal rule, hence τ(T)≤t. Therefore w(T)>w(B): the chooser strictly envies that trim. This single normalized monotone w defeats every allocation. The strict gap is at least 1; there is no tie ambiguity. The witness is generally not additive.

Consequently for each fixed profile of known valuations, **EFX₀ exists for every possible normalized monotone last row iff U* is nonempty**. Equivalent game: a defender chooses an offer, then a known-feasible response; a challenger points to a known-owner trim. Defender must point to another offered block containing the trim and repeat. A surviving closed set is an infinite-play safety strategy; deletion rounds rank losing histories. This is stronger than a certification method: failure of this fully adaptive closure truly refutes the one-arbitrary-monotone-row existence statement for that known profile, in contrast to failure of a prepared-partition subfamily. It does not refute the all-additive conjecture.

**Minimal remaining invariant.** Let F_t=↓U_t. To prove existence with one arbitrary monotone row, it is enough to find at least one known-feasible B that is never removed. In particular it is enough that every T appearing as a known-owner trim in all possible responses can be placed inside some known-feasible offer (then U₁=E and is already closed), but this stronger criterion is not necessary. An exact obstruction must instead recursively separate every response for every offer via its first unsupported trim. Since the offer family may omit nonmaximal blocks without loss, one only needs to inspect antichains of feasible offers; removing a nonmaximal offer does not change downward closure and cannot affect another block's support. If using a restricted family of responses or a fixed shape menu, the converse constructs a counterexample only against that family, not against ordinary EFX₀.

## A short constructive subcase from the flexible menu

Let the three known owners have distinct singleton anchors p₀,p₁,p₂. Put R equal to all other goods. If every known owner i values pᵢ at least as highly as every one-good trim of R, then the four offers {p₀},{p₁},{p₂},R are closed. For the offer R, give each known owner her own singleton. For the offer {pᵢ}, give i the whole R and give the other known owners their anchors. Owner i sees only singleton rival blocks, and the other two cover all trims of R by the assumed bound. Trims of known blocks lie below R (or are empty) and are therefore all supported. This works for any number of goods or any number of known agents, even nonadditive monotone known valuations. The reverse use of R as a known owner's large bundle is what the adaptive family exploits; a construction requiring every cut to offer all remaining blocks would require additional swaps.

## Toward a first-drop invariant

Every singleton offer is initially feasible in the main application: freeze it for the fourth agent and apply the proved three-additive EFX₀ theorem on the other goods; a rival singleton leaves zero when trimmed. Therefore all zero- and one-item requirements are supported at the first round. With at least one feasible response in which every known bundle has size at most two, all required trims are supported at that round, though such a shape cannot exhaust nine residual goods after a singleton offer. As a more useful sufficient condition, suppose there is an admissible response whose known bundles' trims are contained among singleton offers and offers from some independently stable seed, such as the interchangeable singleton anchors plus R above. That response survives all rounds and can expand the final menu. A first removal must come from a trim of at least two labels not contained in any candidate offer. If a second genuine removal exists, some previously supported trim of size at least two must have been supported *only* through offers removed in the first round. This precisely identifies what a one-round-stability proof would have to rule out; no such proof is claimed.

## Four distinct offers can be necessary

The following strictly positive integer rows have a universally valid four-offer menu, but no menu of size at most three, even with all labeled responses allowed:

```text
34 89 12 100 34 56 34 34 78 12
67 12 67 23 23 67 45 1 89 56
89 23 1 78 89 89 78 89 1 12
```

A row of the table below lists the chooser's offer in the first column and a response for rows 0,1,2 in the remaining columns:

| Offer | Known row 0 | Known row 1 | Known row 2 |
|---|---|---|---|
| {0} | {1,5,9} | {6,7,8} | {2,3,4} |
| {2,3,4} | {1,5,9} | {0,8} | {6,7} |
| {6,7,8} | {1,5,9} | {0,2} | {3,4} |
| {1,5,9} | {2,3,4} | {0,8} | {6,7} |

Known-owner allocation and all deletion inequalities are checked directly in `efx_adaptive_offers_verify.py`. For the lower bound, enumerate all unlabeled partitions into one through four blocks, including cases with empty chooser or known bundles; for each partition enumerate every injective EFX-eligible placement of the known rows into its four blocks (zeros pad to four). A block is eligible for known row i iff its value reaches or exceeds every block's trim value in that row. Each feasible chooser block has a recorded family of genuine requirement sets from all responses. Exactly 161 distinct blocks are offered. Any closed menu has the same downward closure after dropping nonmaximal offers, so it suffices to enumerate antichains. There are exactly 161, 11,984 and 564,646 feasible-offer antichains of sizes 1, 2 and 3; none is closed. This does not mean a chooser with a known valuation individually needs four plans. It is a lower bound on the number of distinct blocks of a common chooser menu for this fixed known triple.

## A universal menu can need a six-good offer

For another strictly positive known triple,
```text
75 33 20 8 3 2 1 1 1 1
73 37 16 5 3 2 1 1 1 1
71 48 18 8 4 1 1 1 1 1
```
let R={3,4,5,6,7,8,9}. The adaptive checker finds 131 feasible offers including empty and first removes 120, leaving 11 completely supported. Restricting all offers to at most five goods leaves 123 eligible candidates and then deletes every one. The rank witness shows some monotone chooser defeats every such size-capped response. Allowing six leaves a stable 10-offer menu: the three singleton anchors and the seven one-good trims of R. If the chooser takes one of the three singleton anchors, give one of the known agents all of R and the other two the remaining singleton anchors as in the table-free anchor construction. If the chooser takes R∖{g}, give the first two known rows {0},{1} and the third {2,g}. The displayed numbers make every required known-owner comparison weakly true, and each known trim is supported by a listed offer. Thus the minimum possible largest offer in a universally valid menu is exactly six. A different menu can simply offer all seven goods of R (one offer). This separates the number of offers from their required cardinality. It does not say that general additive EFX₀ requires a bundle of size six.
