# Exact certificates for five common good types

## Statement, meaning and limitations

Four agents have nonnegative additive real valuations for ten indivisible goods. Suppose the goods can be partitioned into **at most five common types**, meaning two goods in a type have equal value to each agent. Values may differ across agents and types; no common ranking is assumed. Every input covered by the certificates has a complete EFX₀ allocation: for each observer i, each other recipient j and **every** item g in j's bundle, including zero-valued items,

    v_i(A_i) ≥ v_i(A_j ∖ {g}).

The arithmetic takes place on integer generators of regions containing **all real** valuation rows, not a numerical grid. This is a restricted statement; there is no conclusion for a general 4×10 profile with six to ten distinct columns.

## Reproduction

Requirements: Python 3.10 or later (standard library only) and a C++20 compiler with filesystem support. The run described below used Python 3.12 and GCC 14.2 on 64-bit Linux. The verifier is self-contained and does not import or link the builder. Certificates are large; regenerate locally instead of committing them.

    # Smallest case only: builds, checks, then rejects ten damaged copies.
    python3 -I -S run5.py --smoke

    # All seven. --out must be a new directory. Default: one builder.
    python3 -I -S run5.py --out generated --jobs 2

    # Independent replay, no generation:
    python3 -I -S run5.py --verify-only generated

Alternatively, no Python is needed:

    g++ -std=c++20 -O3 build5.cpp -o build5
    g++ -std=c++20 -O3 verify5.cpp -o verify5
    mkdir generated
    for m in 22222 61111 52111 43111 33211 42211 32221; do
        ./build5 "$m" 3 "generated/$m.bin" || exit 1
    done
    ./verify5 generated

A file argument to the verifier checks **only** the indicated certificate, e.g. `./verify5 generated/22222.bin`. A directory argument checks the census of multiplicities, the expected header for each file, and complete coverage for each. The directory command must end in `PASS all seven multiplicities`. The compressed argument `32221` means three copies of the first type, two each of the next three, and one of the last. The second builder argument, 3, specifies the length of the ranking prefix. An optional fourth argument truncates the builder after a number of roots for debugging; a partial certificate is not a proof.

## Why these checks suffice

### Multiplicities and symmetry

If fewer than five types occur, split groups of identical copies into smaller groups until there are exactly five nonempty groups. This is possible because there are ten goods, and the verifier permits coincidences between groups. Conversely, the count matrix of an allocation expands into actual bundles by distributing copies within each group.

Sort the five positive multiplicities nonincreasingly. Subtracting 1 from each leaves a partition of 5 into at most five positive parts with zero padding. Those possibilities are 5, 4+1, 3+2, 3+1+1, 2+2+1, 2+1+1+1, and 1+1+1+1+1. They give precisely 61111, 52111, 43111, 42211, 33211, 32221 and 22222. The verifier independently enumerates all sorted positive count vectors summing to ten.

Write a row as v = (v₀,…,v₄), per-copy values. With prefix length k, fix the indices of the k highest per-copy values in weakly descending order and require every other coordinate to be at most the kth value. For k = 3 there are 5·4·3 = 60 prefixes. These closed regions cover all nonnegative rows, ties and the all-zero row included. The four rows are independent. Permuting agents or consistently permuting equally numerous types preserves existence. The verifier enumerates all sorted 4-tuples of prefixes, marks every member of each visited orbit, and reads one full tree per least representative. Sorting by agent prefix quotients only the initial prefix list, not the unknown values within each region.

For bookkeeping, for a sorted tuple 0 ≤ x₀ ≤ x₁ ≤ x₂ ≤ x₃ < r of ranking indices the stored position is ∑ᵢ binom(xᵢ+i, i+1), the colexicographic rank of the increasing four-subset (xᵢ+i) of {0,…,r+2}. To see this rank, count all subsets with smaller largest entry and recurse after removing the largest. This indexes exactly binom(r+3,4) positions, 595,665 when r = 60. The checker validates the census and the marked bitset.

### Homogeneous regions and complete branching

Each root is a product of four pointed polyhedral cones, one for each row. Root generators are all nonzero Boolean vectors satisfying its inequalities. Indeed any nonnegative row is a nonnegative combination of indicators of nested superlevel sets, each respecting the prefix inequalities. For reasoning about rays, intersect a row's cone with ∑ v_t = 1. The intersection is a bounded polytope. The zero row itself always satisfies every checked homogeneous inequality, so this normalization loses no case.

An internal node specifies an observer i and an integer normal d. It sends the row to both closed regions d·v_i ≥ 0 and d·v_i ≤ 0, leaving the other rows unchanged. Every row is covered, with ties covered twice. The verifier requires both a strict positive and a strict negative old generator, hence every cut is proper; full dimensionality of each cone is preserved. An initial cone is full dimensional because the rank constraints admit strictly positive rows with strict inequalities.

The important implementation issue is not missing any new ray. A vertex of either clipped polytope is an old vertex on the retained side, or a cut point on a previous edge. For the latter fact, consider the smallest old face containing a new vertex. If that face had dimension ≥ 2, its relative interior through the new point would contain a nontrivial segment in the cutting hyperplane, contradicting extremality. A genuine new point therefore lies in the relative interior of an edge, whose endpoints are on strictly opposite sides.

For such endpoints a and b in five dimensions, their common active homogeneous inequalities contain at least three linearly independent normals: the edge spans a two-dimensional face of the cone. Equivalently, at an interior point of the edge, the solution space of the active equalities together with the normalization has dimension one; the inactive inequalities are locally strict. The checker considers every strict opposite-side pair and tests this rank condition directly by integer elimination. Let x = d·a > 0 and y = −d·b > 0. It inserts the primitive integer direction of

    y a + x b.

This direction is nonnegative, has zero dot product with d, and is a positive linear combination of the endpoints. Its old active indices are exactly the intersection of the endpoints' active sets; the cut constraint is added. Old zero-sign rays are retained on both sides with the new active index. Any redundant generator retained is harmless: all retained points are in the true region and no true vertex is omitted.

### Arithmetic bounds

The verifier reads normal entries in [−10,10], restricts a row to at most 63 active-index positions, and uses signed integers of at least 64 bits. Four independent active normals determine a vertex ray in dimension five. Cofactor expansion bounds each primitive coordinate by 4!·10⁴ = 240,000. At a generated crossing, three independent common active normals together with d are independent (d takes opposite strict signs at a and b). Its primitive coordinates obey the same bound, checked explicitly. Before gcd reduction each crossing coordinate is at most 2·240,000·12,000,000 = 5,760,000,000,000, since |d·v| ≤ 5·10·240,000. The rank test needs two rounds of fraction-free elimination before finding a third pivot, so entries are bounded successively by 10, 200 and 80,000. The root-index computations involve at most 120 ranking prefixes and four-subsets. All these values fit with room to spare. No tolerance or floating-point solver is used.

### Leaves, file framing and trust

A leaf stores a 4×5 nonnegative integer matrix A. Each column must sum exactly to the indicated multiplicity. For each observer i, each rival j and each type t present in j's bundle, the checker requires

    (A_i − A_j + e_t) · v_i ≥ 0

on every retained generator. Linearity proves the same inequality throughout that cone, including v_i = 0. Every leaf therefore supplies an actual complete allocation valid throughout a product of cones. Induction up both children of each cut and then the root-orbit and multiplicity arguments give the statement.

The format is byte-based. The header consists of ASCII `EFX5`, five multiplicity bytes and one prefix-length byte. Trees follow in preorder. A cut consists of byte 255, observer index 0–3, then five coordinates offset by 16, followed by its nonnegative and nonpositive subtrees. Otherwise the byte is the first entry of a row-major 20-byte leaf. Truncation, trailing data, invalid entries, improper cuts, inconsistent column totals and failed EFX₀ inequalities are fatal. The verifier also requires leaves = splits + roots. The untrusted builder's choices of test partitions, candidate center rows, heuristics, and adjacency filter are **not** assumptions in the proof.

## Reproduction record: prefix length 3

| Types | Orbit roots | Splits | Leaves | Max depth | File bytes | Builder s |
|---|---:|---:|---:|---:|---:|---:|
| 22222 | 5,115 | 51,560 | 56,675 | 50 | 1,494,430 | 4.338 |
| 32221 | 99,813 | 11,455,475 | 11,555,288 | 71 | 311,294,095 | 705.322 |
| 33211 | 149,568 | 19,466,156 | 19,615,724 | 67 | 528,577,582 | 977.162 |
| 42211 | 149,568 | 15,587,320 | 15,736,888 | 64 | 423,849,010 | 667.113 |
| 43111 | 99,813 | 27,638,688 | 27,738,501 | 58 | 748,240,846 | 992.339 |
| 52111 | 99,813 | 17,367,208 | 17,467,021 | 58 | 470,910,886 | 515.829 |
| 61111 | 25,149 | 3,547,014 | 3,572,163 | 43 | 96,272,368 | 67.364 |
| **Total** | **628,839** | **95,113,421** | **95,742,260** | **71** | **2,580,639,217** | **3,929.467** |

Times are the individual builders' elapsed seconds on a shared Linux host, not a guarantee or a single wall-clock measurement. Several processes ran concurrently. Reserve at least 3 GB disk for certificates plus normal compiler overhead. The seven file sizes equal 10 + 7·splits + 20·leaves per file. The smoke check regenerated the 1,494,430-byte example with an identical hash and rejected ten corrupted variants. A separate undefined-behavior-sanitized build of the checker passed examples 22222 and 33211.

A second implementation, `audit_cones.cpp`, specializes to prefix length 3. It explicitly enumerates six initial rays, uses the absence of a third vertex on the common minimal face to identify edges, compares values after subtracting each rival's cheapest present item, and checks the orbit count via Burnside's lemma. This contrasts with active-normal rank, individual deletion inequalities and orbit bitsets in the primary checker. To replay the same seven locally generated files:

    g++ -O3 -std=c++17 audit_cones.cpp -o audit_cones
    ./audit_cones --all generated

The second checker should print seven PASS lines and exit with status zero. The final cumulative counts must match the table. The SHA-256 manifest in `five.sha256` is for byte-level reproduction, not a substitute for either checker. From the directory containing the generated binaries, run `sha256sum -c ../five.sha256` if available.

**Observed acceptance.** Both directory commands above passed all seven cases, including 43111 (the largest tree family) and 32221 (greatest depth). Primary replay via `run5.py --verify-only` took 144.8 seconds including compilation and SHA-256 checksums; the separate, already compiled checker took 75.015 seconds. Every row count and depth agreed. A separate `sha256sum -c` run passed all seven files.

This is a computer-assisted result for a restricted valuation class, not a Lean formalization or an external peer review. Related context: [Alkassar, Fouz and Mehlhorn](https://arxiv.org/abs/2608.08590) study unrestricted additive valuations up to nine goods for four agents. No priority claim is made.
