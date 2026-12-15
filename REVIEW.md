# Four agents, ten goods, at most four types: review and replay

**Scope.** This is an exact, computer-assisted result for a restricted domain.
There are exactly four agents and ten indivisible goods. All goods must be allocated.
A type is a set of copies to which **every** agent assigns the same value **within that type**.
The four agents may disagree arbitrarily on all type values; each value is a nonnegative real.
The certificate concerns at most four **good types**, not a bound on the number of agent
preferences. It is not a proof of the unrestricted four-agent, ten-good problem. It is not
a Lean formalization, and has not been peer-reviewed.

## Claim and proof bridge

For this domain there exists a complete EFX₀ allocation. The proof is a finite
cover coupled to an exact verifier.

1. Use four nonempty types. If there are fewer, split a type with at least two
   goods into two nonempty equal-valued types repeatedly; ten goods suffice.
   Splitting changes no bundle values. Sort the four positive multiplicities
   in decreasing order. Each is at most seven, and the verifier independently
   enumerates all quadruples from 1 to 7 summing to ten, sorting and deduplicating.
   The nine possibilities appear below. A zero value is not an absent good.
2. For each agent let `v = (v0,v1,v2,v3)` be the per-copy value vector. A complete
   allocation is a 4-by-4 nonnegative integer matrix with the given column sums.
   Write `Xi` for row i. For i ≠ j and every type t with `Xj[t] > 0`, check
   `vi · (Xi − Xj + et) ≥ 0`, where et is the t-th unit vector. These are exactly
   the EFX₀ inequalities; one may delete **any** good, including a worthless one.
   Any count matrix lifts to a labelled allocation by distributing actual copies.
3. A permutation p of the four types gives a closed ranking cone
   `v[p[0]] ≥ v[p[1]] ≥ v[p[2]] ≥ v[p[3]] ≥ 0`. The 24 permutations cover all
   nonnegative rows, with harmless overlap at ties. All-zero rows are included
   directly; there is no normalization by a potentially zero sum. Independent
   agent relabelling and simultaneous type relabelling **preserving multiplicities**
   leave existence invariant. The verifier starts from every one of the 24⁴
   labelled ranking profiles, sorts the agent ranks and partitions the resulting
   list into orbits under all admissible type permutations. Each orbit gets one
   root. There is no assumption that different agents use the same ranking.
4. At each internal node we cut exactly one agent's cone with the closed halfspaces
   `d · v ≥ 0` and `−d · v ≥ 0`. Both children must be present, including at
   ties. Thus every path describes a product of four closed polyhedral cones,
   and the leaves cover the full domain. The verifier enforces the exact list
   of roots and consumes the entire file without allowing extra or missing bytes.
5. Every cone lies in the nonnegative orthant. Except for its origin, it can be
   sliced by `v0 + v1 + v2 + v3 = 1` to obtain a compact polytope. At each vertex,
   the active homogeneous face normals must contain three linearly independent
   vectors: otherwise a nonzero direction orthogonal to the active normals and
   the slice normal would allow motion in both signs, contradicting extremality.
   The normal matrix of any independent triple has a one-dimensional kernel.
   The signed 3-by-3 minors give its generator, using only integer arithmetic.
   The verifier enumerates all such triples, orients nonzero generators into the
   nonnegative orthant if possible, and retains only directions satisfying every
   path inequality. This includes every vertex direction, also if the slice is
   lower-dimensional. An empty set of rays fails closed. The origin satisfies
   all the homogeneous inequalities automatically.
6. The verifier checks the matrix totals and every EFX₀ inequality on all retained
   rays at each leaf. By linearity, these checks imply the inequalities everywhere
   in that leaf's cone product, with no discretization of possible real profiles.
   By 1–5 the nine successful forests imply the stated claim.

## How to reproduce

Use a 64-bit Python environment. Reference run: CPython 3.12.16 with NumPy 2.3.5.
The search generator requires NumPy; the verifier uses only the Python standard
library. Certificates are generated locally (about 15 MiB in total). No network,
solver, external dataset or precomputed binary is used by the proof programs.

```sh
python -m pip install numpy==2.3.5
python run_four.py --out certificates --jobs 2
# Independent replay on the already generated files, without NumPy:
python -I -S verify_four.py certificates
```

For a quick benchmark, the previously timed-out (3,3,2,2) family alone:

```sh
python build_four.py 3 3 2 2 --out 3322.bin
python -I -S verify_four.py 3322.bin
```

A failure, exception, timeout or missing certificate is not a positive result.
No heuristic, center-point search, fixed-width arithmetic or adjacency test from
the generator is trusted. Only the mathematical bridge above and the separate
verifier are needed once valid files exist. The verifier does not import the generator.

## Certificate format and reproducibility

The header is the five bytes `EFX10` followed by four single-byte multiplicities.
Trees are in lexicographic order of canonical root representatives; each permutation
is numbered lexicographically. A preorder tree consists of either `0xff`, a one-byte
zero-based agent number and four coefficients encoded by adding 16, followed by
the positive and negative subtrees, or eight bytes packing the sixteen row-major
matrix entries two per byte, high nibble first. A valid leaf cannot start with
`0xff` since its entries are at most seven. The verifier derives the root list
from the header, not from the search code. In directory mode it also checks
the header against each expected filename.

## Recorded verification

All nine replays were accepted: 61,776 roots, 1,071,872 cuts, and 1,133,648 leaves.
The counts, rather than elapsed time, are the stable benchmark. One reference
run of the (3,3,2,2) case took about 16 s to generate and 10 s to replay.
Run times depend on the machine.

```text
PASS (3, 3, 2, 2) Counter({'leaves': 72438, 'cuts': 67992, 'roots': 4446, 'depth': 43})
PASS (3, 3, 3, 1) Counter({'leaves': 7630, 'cuts': 4666, 'roots': 2964, 'depth': 46})
PASS (4, 2, 2, 2) Counter({'leaves': 9630, 'cuts': 6666, 'roots': 2964, 'depth': 23})
PASS (4, 3, 2, 1) Counter({'leaves': 374945, 'cuts': 357395, 'roots': 17550, 'depth': 46})
PASS (4, 4, 1, 1) Counter({'leaves': 84533, 'cuts': 80087, 'roots': 4446, 'depth': 35})
PASS (5, 2, 2, 1) Counter({'leaves': 208868, 'cuts': 200054, 'roots': 8814, 'depth': 45})
PASS (5, 3, 1, 1) Counter({'leaves': 145111, 'cuts': 136297, 'roots': 8814, 'depth': 40})
PASS (6, 2, 1, 1) Counter({'leaves': 117315, 'cuts': 108501, 'roots': 8814, 'depth': 35})
PASS (7, 1, 1, 1) Counter({'leaves': 113178, 'cuts': 110214, 'roots': 2964, 'depth': 26})
```

Reference SHA-256 digest per binary (for comparison, not a substitute for replay):

```text
a10e5eb8283a0a572486d50a9b7adddff241b77f52da25f39636936864da3031  3322.bin
f278e32fe3a862ab8be5f11b793982f4256a55cf8901630afa81c01fffac030f  3331.bin
5fc7368dbd94fb8fcd1e86d68438c526574c83f1bf101103b4bbcde3b35a239c  4222.bin
2b6dab96da6ccfcb08dd6550bdcbc87e1d94579439471bcce78162af7eb60544  4321.bin
c81c54540ba81d494b907e932b0369eb31b9898d3158f3ddc8eb35333080f027  4411.bin
701e8115b05cc8360e97fe6cb48fa3a8549dd8eb80c8e9b6415454ae36cc9624  5221.bin
89f12355a986a8c5b6befe4bcf18fe7bd6917b508fb880fbbd7ff070699d0f7b  5311.bin
43f4fc69a4bd1eca2b2e95fcc4be09e66ac4cbc6a6ff1e9289a83451464af7da  6211.bin
f245047e1ad0a60bd9b30df36ad2e4b1ad6057b79c47343297b78f6116aeab01  7111.bin
```

## Related work and limits

- [Alkassar, Fouz and Mehlhorn, arXiv:2608.08590](https://arxiv.org/abs/2608.08590)
  treat up to **nine** goods for unrestricted nonnegative additive valuations.
  Their result is not used as a premise here.
- [Atashbar, Hexagon 2612.00537 v1](https://hexagonmath.org/2612.00537v1)
  develops the cone-certificate approach for **three** types of goods.
  Here the dimension is four, so the verifier uses triples of active normals.
- [Maraquin's public run summary](https://github.com/calixtemaraquin/efx-four-agents/blob/main/results/SUMMARY.md)
  reports closures for eight ten-good four-type families and a timeout for
  (3,3,2,2). A timeout is not a mathematical obstruction. All nine families are
  generated and checked here without importing any earlier certificates.

The computation does not establish priority. The unrestricted case with more than
four good types is not certified by this package. The per-profile checker, if present
in the same repository, is a different tool and does not prove this theorem.

## Independent review checklist

1. Derive the EFX₀ inequalities directly, including zero-valued deletions and empty bundles.
2. Check that all nine multiplicities and all ranking orbits are covered without imposing agreement across agents.
3. Check the two halfspaces at each cut, the ray enumeration on lower-dimensional faces, and exactly why a zero valuation row is included.
4. Rebuild and replay the certificates. Check a reported failure in the verifier before drawing a mathematical conclusion.

An independent reviewer of the code replayed all nine certificates with the same standalone verifier and inspected the mathematical coverage argument. This is a second review and replay, not a third implementation or external peer review.
