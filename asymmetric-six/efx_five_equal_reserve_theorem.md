# Exact repair of maximal five-good offers with identical reserve columns

## Positive baseline statement

Fix ten labelled goods and three **strictly positive additive** utility rows. A feasible offer B is one that a fourth, not yet valued chooser could receive, after assigning the complement to the three known owners so every known owner's EFX₀ comparison holds, including comparisons to B. Let E be the set of all such feasible offers and D its downward closure. Write F(E) for offers with at least one feasible response in which every one-good trim of a known bundle is in D.

**Theorem.** If B is an inclusion-maximal feasible offer of size five and all five goods of B have the same valuation column for the three known rows, then B lies in F(E). In fact, either B has a feasible response whose known bundle sizes are 2,2,1, or for *every* feasible response to B, each of its three nontrivial known trims is contained in some feasible offer. Different trims can use different offers. Identical columns are an assumption only about B, not the five remaining goods. The three known rows can disagree arbitrarily.

This is a local one-round statement. It does not imply B survives all future rounds for an instance with other unsupported maximal offers. If every maximal offer in an instance is handled by the theorem or some companion condition (for example positivity and size at least six), then the maximal family itself is closed. The unrestricted four-agent ten-good EFX₀ problem is not solved. No claim is made that a fixed B theorem carries to zero weights by perturbation; B can become infeasible under a small perturbation, even if it had been feasible at the limit. Strict positivity is used in the proof below.

## Reduction

Every singleton is a feasible offer: apply the published [three-additive-agent EFX theorem](https://arxiv.org/abs/2002.05119) to the nine other labels, as a singleton has empty trim. Each known owner in any feasible response to a size-five offer must have a nonempty bundle: a trim of the five-good offer is strictly valuable, impossible for a known owner holding nothing. The only complementary size patterns are then 2,2,1 and 3,1,1 up to permutation. In 2,2,1 all requirements are singleton or empty and are supported. In the other shape fix any feasible response and relabel known agents and the five complementary labels so the response is (012,3,4,B). If some pair of the triple is not supported, relabel 0,1,2 within the triple so that pair is {0,1}. This changes neither feasibility nor the equal-column condition. The remaining negated theorem is shown inconsistent below.

For each known row i use six real variables: its values for labels 0–4 and one common value for a reserve copy. Scale each row by the reciprocal of its strictly positive minimum, making all 18 quantities at least 1. Every comparison is homogeneous within a row so this changes no feasible offer. Evaluate a block as a subset S of the five labelled complementary goods and a count c of reserve copies. Its utility in row i is the sum of the values of S plus c times the reserve-copy value. To check EFX₀ of known owner i, for each rival block delete each actual complementary good in turn; also, if c>0, decrement c once to account for deleting any reserve copy. The check is linear and exact even if different rows rank all distinct labels differently.

The constraints say:
- All 18 variables at least one, and the displayed response (012,3,4,B) satisfies every known comparison.
- No 2,2,1 complementary response exists with B retained by the chooser (90 labelled alternatives).
- No complete feasible offer strictly containing B exists (240 labelled alternatives). The only relevant strict supersets are B plus one or two of the five old residual labels: if adding at least three, fewer than three goods remain for the known owners, so someone must be empty and violates comparison to the positive trimmed offer. Testing all feasible responses to the two possible enlarged sizes is necessary, not just testing extensions of the original fixed partition.
- No complete feasible offer containing the marked pair {0,1} exists (2,026 labelled count alternatives). The chooser can also receive any remaining complementary label or reserve copy; all placements and all copy counts compatible with nonempty blocks are included, not merely exact offer {0,1}. Three known blocks must be nonempty because the offer contains at least two positive labels. Every physical allocation with distinct labels of B maps to exactly one such count state, and every count state lifts to a physical allocation since any assigned copies have interchangeable values.

Negate the conjunction of comparisons for each failed alternative. The root is a finite quantifier-free linear real arithmetic formula with 2,380 distinct assertions, after treating repeated syntactic atoms as sets. Its contradiction is verified by the exact certificate.

## Reproduction / scope

```sh
python3 efx_five_equal_reserve_export.py > proof.json
sha256sum proof.json
python3 efx_five_equal_reserve_kernel.py < proof.json
```

The exporter (untrusted, needs `libz3.so.4`) builds an SMT formula from a walk over subsets offered to the chooser followed by owners and reserve copies. The rational kernel (Python standard library) enumerates all 4^5 ownership words for labelled complementary goods and completes with a composition of the five copies. It builds exact Fraction vectors directly for each individual deletion and regenerates the observation lists independently. It then type-checks the supplied acyclic DAG, validates all asserted leaves against its own formula, and verifies local arithmetic implications by rational Fourier–Motzkin checks and Boolean proof rules, ending in unconditional contradiction. This is neither an untrusted UNSAT assertion nor a Lean formalization. The exact kernel implementation comes from, and uses the same trust base as, the audited lower-cone secretive-closure proof; this note has a new independent assertion generator.

Reference run: 14,264 DAG nodes, 8,817 checked inference steps, 515,402 bytes, SHA-256 `b2d3fa941c162fab4754a0b77afa7be444bbffef35debfacc4d128c007252cd2`. A different solver version may generate a different sound proof. The regenerated census is exactly 90/240/2,026 and remains independent of the exporter's search. There is no assumption on how a support splits B: the directly verified obstructions in `efx_adaptive_five_indivisible_reserve.md` show that, even for equal columns, one cannot require three reserve goods to stay together, nor require each known owner to retain an old residual label.

## Extension A: five identical reserve columns, allowing any zero values

**Theorem A.** The same result B∈F(E) holds for **all nonnegative additive known rows**, with five identical reserve columns. More precisely, either B has a feasible response with all known block sizes at most two, or every one-good trim of the largest known block of every feasible response is contained in a feasible offer. The alternatives now include genuinely empty known blocks. This is proved directly at the boundary, not by perturbing the hypothesis that a fixed B is feasible.

A sorted triple of sizes summing to five is either 2,2,1 (all trims singleton/empty), 3,1,1, 3,2,0, 4,1,0, or 5,0,0. In the latter four cases there is exactly one known block of size greater than two. Sort the owners with that block first, then label its goods so an unsupported one-good trim, if any, consists of its smallest labels. This choice is just permutation symmetry; no valuation ranking assumption is imposed. The remaining known blocks have only trivial trims and therefore do not matter to the unsupported target. The four corresponding shape/mask arguments are 311/3, 320/3, 410/7, 500/15, where the mask uses bits 0–4 for the residual labels.

Independent shape census: 90 small-size alternatives, 781 labelled assignments with a strictly larger offer, and 3,584/3,584/896/224 marked-trim-containing offers together with all their counted responses. The maximality count 781 is the number of ownership words on the five residual labels in which at least one goes to the fourth agent, namely 4^5−3^5. It includes all bigger offers and all empty known blocks, unlike the positive baseline. The marked-trim alternatives also include all placements of the nonmarked residual labels, all compositions of the reserve copies, and all empty known blocks. Inputs only say values ≥0. The kernel admits the directly recomputed assertion and its equivalent version with universally true constant inequalities removed, to account for Z3 registering a reduced clause when some owner is empty.

```sh
for spec in '311 3' '320 3' '410 7' '500 15'; do
    set -- $spec
    python3 efx_five_equal_reserve_nonneg_export.py "$1" "$2" > "proof-$1.json"
    python3 efx_five_equal_reserve_nonneg_kernel.py "$1" "$2" < "proof-$1.json"
done
```

| Known shape | DAG nodes | Checked inferences | SHA-256 |
|---|---:|---:|---|
| 311 | 19,716 | 12,875 | `e9939cbfc172d3f9aae3dbaa0dc35dd6be03e968b13a860ab885dfd5a157e534` |
| 320 | 4,571 | 2,264 | `bf7ebc249764a3700c120d7b9a29e631e151719a00b5905b95b56fee24339f44` |
| 410 | 759 | 270 | `cf8348b5bc86d9ef706eaa9a4ba19e50e6159aed23c8dc5c7904336fc2b8a0b5` |
| 500 | 598 | 181 | `661ac51986f9bbb6ad5746c704cee59ac105f3cd26e0fe00b0bf530a91c9335b` |

## Extension B: four identical reserve columns and one arbitrary reserve label

**Theorem B.** The positive baseline holds if only **four of the five reserve goods share a column**; the fifth reserve label is unrestricted. This variant still assumes all known valuations are strictly positive. The four-copy count can be decomposed by four-bin compositions, and the exceptional reserve label is in the offer when testing B or a superset of B, but may be assigned to any of the four blocks when testing a marked-trim support. It retains its own valuation variable, and its deletion is tested separately from all four identical copies. No value relation or row-wise order between the exceptional label and a copy is used. The analogous 3+1+1 reserve compression was explored but the solver did not finish; no positive or negative result for that regime is claimed.

The 21-variable exact replay checks 48,083 DAG nodes and 31,595 inferences, regenerating 90/240/5,554 candidate states and 5,914 distinct axioms. Its reference 2,037,261-byte trace hash is `e77732c7c789d5e13832b850f8b5f943fbed69e04d2d38b0ee3667c3b0b97bd9`.

```sh
python3 efx_five_exception_reserve_export.py 1 > proof-4plus1.json
python3 efx_five_exception_reserve_kernel.py 1 < proof-4plus1.json
```
