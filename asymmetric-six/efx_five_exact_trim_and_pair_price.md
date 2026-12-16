# Exact trims as offers: separating pair price from full adaptive closure

## New verified statement

Fix ten goods, three additive known rows and an inclusion-maximal feasible five-good offer B. Feasibility is defined only using the three known owners' EFX₀ comparisons including comparisons to the offered block. If B has a feasible response with no known bundle larger than two, singleton-trim support is automatic. Otherwise, in the regimes below, **the actual set obtained by deleting one good from the large known bundle is itself a feasible offer**. No additional goods need to accompany it. This strengthens the earlier `efx_five_equal_reserve_theorem.md` conclusion that a trim merely lies in the downward closure of feasible offers.

Verified regimes:
- The five goods in B have identical known-row valuation columns, with arbitrary nonnegative additive values including zero, and arbitrary complementary columns.
- Four goods in B have identical columns, the fifth is arbitrary, and all known singleton values are positive.
- Three goods in B have identical columns, the other two are arbitrary, and all known singleton values are positive. This case in particular settles an earlier inconclusive larger-offer search.

The statement is still one-round and local, not a result for all unrelated offers of a given instance. It does not establish unrestricted 4-agent 10-good EFX₀.

## Why the certificate is smaller and exact

Use the same relabeling, ownership-word and reserve-copy-count reduction as the preceding theorem. After marking a particular nontrivial trim T, count only responses offering **exactly T**: there are no reserve copies at the chooser and every unmarked complementary label is allocated to a known row. If there is a known-bundle size ≤2 response it is done; otherwise the negated assertion requires the listed baseline shape to be feasible, B to have no feasible proper superset, and every exact-T response to fail at least one known comparison. The independent replay recomputes the entire input from these allocation shapes; checking the certificate does not invoke Z3.

For nonnegative valuation rows and five equal reserve copies, the small/maximal counts are 90 and 781 labelled states, respectively. The number of exact-T count states for a marked k-subset is 3^(5−k)·C(7,2). Here C(7,2)=21 counts weak compositions of five identical copies into the three known bundles. This gives 567, 567, 189, 63 in the four row shapes; empty bundles are expressly allowed. The fourth bundle is T, not generally empty. Positive 4+1 has 90 small/240 maximal states; the uncompressed exceptional label chooses one of the three known owners, and the four-copy composition has C(6,2)=15 possibilities. Among its 3^4·15=1,215 initial labelled exact-pair states, 978 have all known bundles nonempty and thus need testing. Positive 3+1+1 instead has two exceptional labels, representing 3^5·C(5,2)=2,430 labeled count assignments before requiring all known bundles nonempty, and 2,049 afterward. Both certificates compare all deletions, including any exceptional reserve label separately from the identical copies.

```sh
for spec in '311 3' '320 3' '410 7' '500 15'; do
    set -- $spec
    python3 efx_five_exact_trim_nonneg_export.py "$1" "$2" > "proof-$1.json"
    python3 efx_five_exact_trim_nonneg_kernel.py "$1" "$2" < "proof-$1.json"
done
for d in 1 2; do
    python3 efx_five_exact_pair_exception_export.py "$d" > "proof-exception-$d.json"
    python3 efx_five_exact_pair_exception_kernel.py "$d" < "proof-exception-$d.json"
done
```

| Reserve regime; baseline shape | DAG nodes | Checked rules | SHA-256 |
|---|---:|---:|---|
| Nonnegative 5; 311 | 14,452 | 9,422 | `54acf5b3603abede9c5cf681a95979bf746cfd50453a802740a9e4a65df9d045` |
| Nonnegative 5; 320 | 7,276 | 3,730 | `32bd9bb77c6ccb91f2ff7d0a0d76cbeadd57bd5085988d525ea2e6a5f6680464` |
| Nonnegative 5; 410 | 934 | 344 | `f86aa03797fe26fc783dd851c625aeabce84b21794821229b062f988dec9c4ad` |
| Nonnegative 5; 500 | 490 | 149 | `078f66b2ba87e90c3729220dd4d892aca8b6e3da3c1550fc09054087db9a1ba6` |
| Positive 4+1; 311 | 40,280 | 27,735 | `8bab55082a47fb1436327b429078ee4acad11885dc3aadc9145c48e9010e2d7a` |
| Positive 3+1+1; 311 | 278,296 | 225,869 | `d19620e8483ee8d08d0fccfa0b7c46c9b7dc5f6ded0aba266ca7ad7c4e0977a6` |

## Analytic frontier: which “price of choosing a pair” must be paid?

Use the original known completion (X,p,q,B), with X={a,b,c}, and mark T={a,b}. The remaining eight goods are Y=B∪{c,p,q}. In known row i the *outside floor* is h_i=max(v_i(a),v_i(b)). An exact-T response is precisely a three-agent EFX₀ partition of Y in which every row meets h_i. This differs from Pareto-preserving augmentation: only h_i matters, not the original own-bundle value. In the original allocation the two singleton owners already reach the marked-pair floor; the triple owner may not after giving away T.

For maximality, let q_i=v_i(B)−m_i and m_i=min_{g∈B}v_i(g). After adding an old residual label x to B, the new floor imposed on row i is exactly q_i+max(v_i(x),m_i), not the minimum. Testing B+x in the positive-row setting is an exact weighted Hall question on each of six possible 2+1+1 partitions of the residual four labels. In the row i versus block C graph, use eligibility v_i(C)≥max(q_i+max(v_i(x),m_i), t_i) where t_i is the value of the larger singleton in the particular residual pair. When C itself is the pair, its value is automatically at least t_i, so this formula includes exactly the legal comparisons. B+x feasible iff one of the six graphs has a perfect matching. Similarly, with positive rows B+x+y imposes only thresholds on three remaining singletons, so no remaining deletion comparison is nontrivial. This is a small exact algebraic encoding of maximality, not a proof that the marked-pair floor on eight goods is simultaneously attainable with EFX.

A ruled-out strategy is to retain the two existing singleton labels at the same known owners and distribute only the released reserve goods. The sharp third fixture from `efx_adaptive_five_indivisible_reserve.md` has 600 labelled supports for trim {0,1}, including every permissive superset offered to the chooser. In none do both original singleton holders retain their original labels from the feasible starting response (012,3,4,B). Thus a genuine three-way rematch is sometimes necessary, even before dealing with different reserve columns. More wholesale strategy failure: merely proving a disjoint eight-good partition meeting h_i does not prove EFX; the original adaptive boundary fixtures already separate these conditions. In the original baseline (X,p,q,B), the first marked-pair exchange only loses utility for the old X-holder; the other two may trade their singletons provided they keep reaching h_i. The old X-holder should therefore be the one whose new attainable value is optimized subject to the other two floors, rather than using old utility as a constraint for all three.

The closest technique in [Alkassar–Ashuri–Fouz–Mehlhorn, §3](https://arxiv.org/pdf/2611.37774#page=5) treats one reserved chooser and only **two** known owners. Their two-threshold cut and choose handles both floors using compatible valuations. A direct three-owner Pareto extension is ruled out by [Chaudhury–Garg–Mehlhorn, Theorem 21](https://arxiv.org/pdf/2002.05119#page=21). [Alkassar–Fouz–Mehlhorn's additive ≤9 theorem](https://arxiv.org/pdf/2608.08590#page=5) does not fix a reserved chooser block: its hand case assigns distinct favorites then drafts, while other cases use region-specific witness menus selected using *all four* additive rows. Its useful ingredient here is row-wise ordinal matching to discard dominated deletion inequalities, not an implication that marked-pair thresholds are preserved. [Cui–Wang–Wei's monotone m≤n+4 proof](https://arxiv.org/pdf/2612.20620#page=4) does preserve outside singleton utilities, but allows these singleton labels to change hands via an auxiliary matching of intentionally overlapping pair copies. That aligns with the verified ownership rematch obstruction; its seven-good core with thresholds bounded by top singleton is not itself the eight-good exact-pair floor problem above.

Targeted positive integer tests with arbitrary reserve columns found no exact-pair counterexample in 6,657 profiles satisfying the fixed 311 start, B maximal and no 221 response. Tests are not a coverage proof. Current mathematical question: turn the simultaneous failure of the six Hall tests per B+x, the B+x+y tests, and absence of 221 into the correct allocation of eight goods with outside floors h_i. More useful than guaranteeing every owner remains at her old utility would be an exchange that preserves only the weak floors of the two old singleton holders.

A useful sequential-search target: starting from the eight goods after fixing T, give one greedy favorite each in some agent order, then allow an arbitrary five-pick word (not necessarily cyclic) for the remainder. A separate targeted probe found such a sequence for each marked pair in every qualifying profile across 1,200 generated trials. This only suggests a smaller structural family worth proving or falsifying; it is not the known regular-row greedy-insertion theorem, and the sample is not proof.
