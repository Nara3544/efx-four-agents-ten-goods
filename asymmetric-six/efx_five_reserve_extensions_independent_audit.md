# Independent verification: nonnegative equal-five reserve and positive four-plus-one reserve

I checked the theorem's reduction, both source pairs, and the regenerated formulas against a third enumeration. The theorem applies to the first deletion round only. Support from an offer that is itself deleted later cannot be counted toward eventual closure. If every initial inclusion-maximal offer survives the first round, the downward closure is unchanged and the surviving maximal family does give a closed menu; that is a separate conditional inference.

## Boundary and symmetry

With an offer of size five, a complete response distributes five remaining labels among three known owners, giving exactly the five sorted size triples 221, 311, 320, 410, 500. In 221 every trim is singleton or empty. A singleton is initially feasible by the three-additive-agent EFX₀ theorem on the nine-label complement, with no new envy of the offered singleton's empty deletion; the empty set is contained in each singleton. In the other four cases exactly one known block exceeds two labels. If some nontrivial trim is unsupported, relabel its owner to 0, its surviving trim-labels to the initial labels, and the deleted label to the last position of that initial owner block. This is an allocation relabeling, not a preference order, and preserves equality of the reserve columns. The marked masks are 3, 3, 7, and 15 respectively. Nonnegative rows may have empty bundles and live zero goods, and this proof includes all of them without perturbing maximality.

Indeed, when checking all strict supersets of the fixed reserve in the nonnegative regime, the 31 possible strictly enlarged subsets give 781 owner assignment words; all known owners may be empty. For each marked trim, any unmarked complementary label can be assigned to any of four agents, and any reserve copy count in any block is allowed; three, two, or one unmarked labels remain, hence 4³, 4², or 4 choices times 56 count compositions. These counts are candidate dispositions rather than numbers of feasible offers. Removing the kernel's constant-true comparison 0 >= 0 during local normalization changes no formula; false constants are not removed. Each copy-count disposition lifts to real labelled allocations and each tested decrement matches every deletion of one equal-column copy.

In the positive 4+1 regime, an offer containing two labels always has strictly positive after-deletion utility for each known row and forces all their bundles nonempty. Thus only 221 and 311 occur for the original B, and its strict supersets can add only one or two labels. The arbitrary exceptional reserve label travels with B for its original response and every strict superset but is independently assigned to any owner in the marked-pair-support check, and its own deletion is distinct from deleting one of the four equal copies. No order or utility relation is imposed on it. Strict positivity must not be silently dropped here: this extension lacks the empty-bundle variants of its own proof.

## Exact verification

An independent physical-mask generator visits all 4^10 assignments of distinct labels first, applying these shape conditions before quotienting identical copy labels. It directly constructs integer row-wise deletion coefficients and compares the exact sets to both rational-checker sources. Every candidate family and canonical assertion set matched:

| Regime | Starting shape | Small / strict-extension / support disposition count | Assertions | Bytes | DAG nodes | Rules |
|---|---|---|---:|---:|---:|---:|
| Nonnegative five equal | 311 | 90 / 781 / 3,584 | 5,901 | 766,640 | 19,716 | 12,875 |
| Nonnegative five equal | 320 | 90 / 781 / 3,584 | 5,904 | 130,004 | 4,571 | 2,264 |
| Nonnegative five equal | 410 | 90 / 781 / 896 | 2,559 | 16,553 | 759 | 270 |
| Nonnegative five equal | 500 | 90 / 781 / 224 | 1,626 | 12,531 | 598 | 181 |
| Positive 4+1 | 311 | 90 / 240 / 5,554 | 5,914 | 2,037,261 | 48,083 | 31,595 |

Fresh sequential runs passed rational replay and their tabulated source hashes. The four nonnegative trace hashes, in starting-shape order, were e9939cbfc172d3f9aae3dbaa0dc35dd6be03e968b13a860ab885dfd5a157e534, bf7ebc249764a3700c120d7b9a29e631e151719a00b5905b95b56fee24339f44, cf8348b5bc86d9ef706eaa9a4ba19e50e6159aed23c8dc5c7904336fc2b8a0b5, and 661ac51986f9bbb6ad5746c704cee59ac105f3cd26e0fe00b0bf530a91c9335b. The positive 4+1 hash was e77732c7c789d5e13832b850f8b5f943fbed69e04d2d38b0ee3667c3b0b97bd9. Python-only exact checking, not external review or Lean.

Run the physical cross-check with python3 efx_five_reserve_extensions_independent.py efx_five_equal_reserve_nonneg_kernel.py efx_five_exception_reserve_kernel.py, passing the two kernels as files.
