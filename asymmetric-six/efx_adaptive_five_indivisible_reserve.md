# A maximal five-offer cannot always be treated as an indivisible reserve

Use ten labels 0–9; three known rows are strictly positive and additive, and the fourth is the chooser. An offer is feasible if some complete response satisfies the EFX₀ comparisons of all known rows, including against the offered block. This note shows two tempting proof shortcuts fail; it does not refute the adaptive menu theorem.

Let B={5,6,7,8,9}, and give the three known rows the following weights:
```
508 507 506 1017 1016 128 128 128 128 128
771 130 1412 2184 2313 128 128 128 128 128
397 265 133  664  663 149 128 128 128 128
```
There is exactly one feasible *unlabeled known partition* with the chooser retaining B: ({0,1,2},{3},{4}). All six assignments of those three blocks to the known rows happen to work. The reserve B is inclusion-maximal among feasible offers.

1. If B is required to stay intact in a single block in every potential response, none of the three pairs 01, 02, 12 is contained in a feasible offer. In particular compressing B into a sort of super-item, even if it remembers its full value and its one-deletion trim in each row, produces a false obstruction.
2. There is no single feasible offer, even allowing B to be freely split, that contains all three pairs (equivalently one containing 012). The three trim supports can have to use distinct offers.
3. Individually each pair has a feasible response. For pair T⊂{0,1,2}, let e be the remaining label. Give known row 0 the set {e,6,7,8,9}, row 1 the singleton {4}, row 2 {3,5}, and give T to the chooser. Only a single label of B leaves its main piece; all comparisons hold directly.

The independent literal verifier `efx_adaptive_five_indivisible_verify.py` loops through 3^5 labelled complementary assignments for the fixed offer and through at most 4^6 compressed labelled allocations for maximality and failed indivisible support; one or more empty known blocks are impossible in these cases because a non-singleton offer has a positive trim. It then checks all 4^7 assignments of goods outside 012 (including to the chooser) to rule out a common support, and directly checks the three split-response witnesses. A fuller original-mask oracle also found 147 of 147 offers surviving. Neither result is based on trusting a satisfiability flag.

Research consequence: a useful small repair lemma has to allow at least one label of B to migrate out of its main piece, and allow the pair trim to move to distinct offers. The stronger four-retained-label conjecture is also false, by the second fixture below.

## Even moving one reserve good can be insufficient

For the same B, take the row weights
```
 447 254 194  702 1278 128 128 128 128 128
2086 130 128 2346 2606 391 391 391 391 391
 388 136 253  643  642 128 128 128 128 128
```
Here the five reserve goods have identical value columns, although the three row values differ. Again B is a maximal feasible offer, and every completion has known blocks {0,1,2}, {3}, {4}; all six known-owner permutations are valid. No feasible offer covering trim {1,2} is supported by any completion in which one of the four blocks contains at least four of the five reserve goods. By symmetry it is enough to treat {6,7,8,9} as a single unit and allow the label 5 to move freely; a check of at most 4^7 labelled partitions suffices. An exact positive response is ({4},{0,7,8,9},{3,5},{1,2,6}), so {1,2} is supported when two reserve goods may move: one goes to the chooser and one to a known block apart from the main piece. The other two pair trims already have an intact-reserve response, ({4},{3},{e}∪B,T), for T equal to either {0,1} or {0,2} and e the remaining label of 012. The full original oracle found all 157 feasible offers surviving. This establishes a sharp largest-retained reserve size of three **for the required trim in this particular fixture**, not for general maximal offers.

## Sharp universal limit of reserve compression: only a pair

The proposed weaker intact-triple restriction is false as well. Again use B={5,6,7,8,9}, with equal reserve columns:
```
763 290 288 1054 1055 192 192 192 192 192
192 193 981 1175 1176 196 196 196 196 196
193 192 981 1176 1175 196 196 196 196 196
```
The offer B is inclusion-maximal; every completion with B held by the chooser uses the same known partition {0,1,2}, {3}, {4} (all six known-row placements are feasible). The pair trim {0,1} cannot be covered by a feasible offer if any block contains three reserve labels. Since all reserve columns coincide, if three of them were together we could take those labels to be 789, and the exact compact verification enumerates only the assignments of eight units (0,1,2,3,4,5,6,789). Among 2,334 choices relevant to either maximality or containing {0,1}, none satisfies all known-owner comparisons. But the ordered split response ({4,8,9},{2,5,6},{3,7},{0,1}) succeeds. The full original oracle independently found exactly 600 labelled known-feasible allocations whose offered block contains {0,1}; all put at most two reserve labels in each block. Those 600 replies split as follows: 120 keep the offered pair exactly {0,1}, distributing B as (2,2,1,0) over known/chooser blocks; 240 offer one added reserve copy and 240 offer two, both with reserve shape (2,1,1,1) over all four blocks. In all responses supporting this trim, each of the three known rows receives at least one reserve label. The full menu survived [149,149], so this is a counterexample to a proof restriction only.

Five reserve labels across four blocks always leave at least one pair of reserve labels together by the pigeonhole principle. Thus **two is the sharp size of a largest reserve block that is always preserved in any witness if one exists**, independent of the still-open question of existence. In the equal-column case it is sound to compress that pair into a fixed super-item by relabelling, provided its full and original one-deletion values are used; allowing a larger universally intact piece is unsound. In the unequal-column case one must also allow the retained pair's identity to vary. These verified obstructions do not determine the general feasibility of repairing the maximal offer.

## A complementary obstruction: known recipients cannot each keep an old residual

One might instead give each known row exactly one of the three nonreserved labels outside the required pair, then distribute the five reserve goods freely. This also fails. Use B={5,6,7,8,9}, with equal reserve columns and rows
```
642  57  56 291  115 175 175 175 175 175
114  57 181 300   56  60  60  60  60  60
744 973  56 859 1718 229 229 229 229 229
```
Here B is maximal and its only labelled known response is ({0,1,2},{3},{4},B). The required pair {0,1} is supported, but **every** one of the 33 labelled known-feasible allocations offering a superset of that pair gives known row 0 no old residual label at all. For offer exactly {0,1} the counts of old residual labels for known rows are either (0,2,1) or (0,1,2), with 11 allocations of each; the remaining 11 offer {0,1,2}, with counts (0,1,1). For example the ordered response ({6,7,8,9},{2,3},{4,5},{0,1}) is feasible. A literal 4^8 labelled replay checks the census. The full menu still closes with all 153 feasible offers surviving.

Together, the four fixtures show a proof cannot generally prescribe which origination groups meet which owners. Even with identical columns in the reserve, a successful repair may need to use all three known owners for reserve labels, or to give reserve-only utility to a known owner. To exploit the size-five structure without a false assumption, compress equal reserve copies by counts while letting the allocation determine both the reserve counts and the old residual label placement.
