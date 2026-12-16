# Independent audit: exact trims as offers

I reviewed both assertion generators, both known rational-checker instances, and theorem reductions. This is stronger than finding some feasible superset: the chooser block must be exactly the marked original trim. It still only covers specified regimes of a fixed inclusion-maximal feasible size-five offer B. In particular the theorem branches: either there is a feasible B response with known block sizes all at most two (cut can already meet initially feasible singleton trims), or **every** nontrivial one-item trim of the largest known block in **every** feasible response is itself initially feasible. If a 221 response exists, exact support for the large-trim alternatives need not be concluded.

## Derivation and candidate census

In a fixed response the three known block sizes sum to five. Sorted size triples are 221, 311, 320, 410, 500. With strictly positive known rows, the size-five B and any competing exact pair impose nonempty trims valued positively, so only 221 and 311 are possible, and no empty known block appears in any compared offer. With nonnegative rows all five shapes are included and exact T searches permit empties. Relabeling the unique large block's owner to 0 and its retained trim to the first labels, without sorting values, makes the masks 3 (311/320), 7 (410), 15 (500). Every nontrivial trim of this response can be tested by symmetry. Singleton/empty support follows from a complete three-additive-agent EFX₀ solution on the complement of an offered singleton, using positive perturbation just for that three-agent result if needed, not for the fixed B hypothesis. Exact T constraints have no copy or other unmarked label at the chooser.

Under positivity the only possible strict supersets of B add one or two complementary labels, with 240 total full dispositions independently rearranging the complement, not merely extending a fixed exchange. For nonnegative rows all 31 possible strict supersets and all 781 labeled completions are tested. In either regime there are 90 alternative 221 dispositions for fixed B. Five equal reserve labels have 21 three-bin copy counts; after marking k original complementary labels, unmarked complementary labels give 3^(5−k) assignments. This yields exact-T counts 567/567/189/63.

In positive K identical copies and D=5−K arbitrarily valued, physically distinct exceptional labels, every exact pair leaves L=3+D labeled residuals plus K equal copies for the three known owners. All L go freely to any known owner. Starting from 3^L C(K+2,2), each of the three possible empty owners costs 2^L(K+1) choices and the three double-empty intersections each contain one. Thus 4+1 has 1,215−240+3=978 and 3+1+1 has 2,430−384+3=2,049. In every candidate every deletion of a labelled complementary or exceptional reserve good is included, and one deletion of any count-compressed copy represents all identical copies. Rank/value relations of the two exceptional labels are not assumed; they may coincide.

The marked pair T={a,b} contributes exact row-wise floor max(v_i(a),v_i(b)) in the EFX₀ problem among the three known rows on eight other labels. This is only a reformulation, not a proof a weak-floor allocation exists for arbitrary reserves. Independent maximality encoding identifies the B+x floor as r_i(B)+max(value_i(x),min_{g∈B}v_i(g)); the six unordered 211 partitions of its four residual labels then give exact weighted Hall eligibility via that floor and the rival pair's maximum singleton trim. The pair assigned to a known agent covers its own trim automatically. Similarly B+x+y leaves three singletons. These necessary obstructions alone are not currently solved for a general reserve.

## Verification

Python cross-check visits every 4^10 physical owner word before quotienting equal reserve labels and compares both candidate layouts and every normalized linear assertion independently. Exact sets match all six:

| Regime, shape | Small | Strict-superset completions | Exact marked trim | Assertions |
|---|---:|---:|---:|---:|
| Nonnegative 5 equal, 311 | 90 | 781 | 567 | 1,913 |
| Nonnegative 5 equal, 320 | 90 | 781 | 567 | 1,916 |
| Nonnegative 5 equal, 410 | 90 | 781 | 189 | 1,520 |
| Nonnegative 5 equal, 500 | 90 | 781 | 63 | 1,370 |
| Positive 4+1, 311 | 90 | 240 | 978 | 1,344 |
| Positive 3+1+1, 311 | 90 | 240 | 2,049 | 2,421 |

Run python3 efx_five_exact_trim_independent.py efx_five_exact_trim_nonneg_kernel.py efx_five_exact_pair_exception_kernel.py. All proof-kernel types and scope are inherited from independently audited reserve scripts. The nonnegative kernel may erase only literal constant comparisons valid over all reals (or allow their unreduced representation), not assumptions specific to learned proof nodes. This is no claim of general EFX₀ or surviving subsequent pruning rounds.

Fresh lower-priority positive 3+1+1 run also regenerated the entire trace and passed exact rational replay: 278,296 DAG nodes and 225,869 checked rules, 16,294,329 bytes including final LF, SHA-256 d19620e8483ee8d08d0fccfa0b7c46c9b7dc5f6ded0aba266ca7ad7c4e0977a6. The five older branches were independently regenerated and checked for exact formula equality here, not re-exported in this round.
