# An offer criterion for an arbitrary last valuation

Let there be n−1 known agents and one further agent with a normalized monotone valuation on labelled subsets. We seek complete EFX₀ allocations, including deletion of goods of value zero. **The allocation and partition may adapt to the final valuation.**

## A finite equivalence, no type assumption

A *plan* is an allocation meeting every EFX₀ comparison of the known agents, including comparisons to the last agent. Its *offer* B is the last agent's bundle. A plan has one *requirement* X = C ∖ {g} for each known agent's bundle C and each good g in it. Write P₀ for the set of all such plans.

Call a nonempty subfamily closed if each requirement of each plan is contained in the offer of some plan of the family. The containing offer may vary between deletions.

**Proposition.** Every normalized monotone last valuation admits a complete EFX₀ allocation with the known rows if and only if P₀ contains a closed nonempty family.

*Proof.* Given a family, take a plan with maximum last-agent value of its offer. Each requirement is contained in an offered bundle, so its value is no higher. This is exactly the last agent's EFX₀ test.

Conversely, form P_{t+1} by removing simultaneously all plans in P_t with a requirement not contained in any offer of P_t. Finiteness gives either a nonempty fixed point, necessarily closed, or eventual emptiness. If P₀ is empty, no completion exists for any last valuation. Otherwise in the empty-limit case, define ρ(X) as the greatest t for which some offer in P_t contains X, with value −1 if no such t exists. Put

    w(X) = ρ(∅) − ρ(X).

Then w is normalized, nonnegative, integer-valued and monotone because ρ is antitone. A plan eliminated at round t (present in P_t but not P_{t+1}) has an offer B with ρ(B) ≥ t and a requirement X with ρ(X) < t. Therefore w(X) > w(B), so that plan fails EFX₀ for w. This defeats every plan. ∎

This is an exact elimination of the universal last valuation, not an assertion that the family exists for arbitrary known agents. It also differs from a secretive-agent partition: here possibly many different partitions are used.

## Lifting from a type-count certificate

Suppose the known agents are additive and assign the same value to any two goods in each common type. The last agent need not share these types, be additive, or be indifferent among copies. Each leaf stores a nonempty family of complete n-by-k count matrices, one row for each agent. The verifier checks:

1. Entries are nonnegative integers and each column uses exactly the given supply.
2. Every known observer meets every deletion inequality on each generator of that observer's current cone, for every matrix.
3. For every matrix and every deletion from a known agent's bundle, the resulting count vector is componentwise dominated by the last row of some matrix in the same family.

Expand every matrix in all ways of assigning its physical copies to the indicated rows. The known agents remain satisfied. For each trimmed **actual** bundle X, condition 3 provides an offer of sufficient counts in every type. First include X in that offer, fill the remaining counts of the offer using unused copies, and then distribute the rest according to the other rows of that matrix. This is a physical realization of an offer containing X, regardless of which copies the observer likes. Hence the expanded family is closed. The proposition gives EFX₀ for any monotone last valuation.

The untrusted builder can omit empty blocks or prune candidate plans without affecting this implication. The converse elimination requires all labelled plans if one wants to infer nonexistence from a failed search. No such negative inference is made by the program.


## Computer-assisted theorem for ten goods

Four agents, ten goods. Assume three of the agents have nonnegative real additive valuations and among these **three rows only** the ten goods have at most five distinct per-good value columns. The fourth agent may have any normalized monotone valuation, may distinguish all ten goods individually, and need not be additive. The following certificates verify existence of a complete EFX₀ allocation for this class.

This contains the all-four-rows five-type case, but does not resolve the unrestricted four-additive-agent, ten-good question. It does **not** give a single fixed partition, nor a Pareto or welfare guarantee. The family certificate is a menu of partitions, any one of which may be selected when the last agent's preferences are known.

For background, [Alkassar, Ashuri, Fouz and Mehlhorn §3](https://arxiv.org/pdf/2611.37774#page=5) use feasible reserved sets and their completions for *three* agents. Here we apply simultaneous elimination and type-symmetric menus for *four* agents. No priority claim is made.

### Certificate details

The cone geometry, exact integer bounds, root-orbit argument and seven multiplicities follow the five-type proof in `REVIEW5.md`, with three ranked known rows rather than four. The necessary points are:

* Refine common known-row types into five nonempty groups if necessary. The nonincreasing positive 5-tuples summing to ten are 61111, 52111, 43111, 42211, 33211, 32221 and 22222. Group labels are globally permutable among equal multiplicities; transport the arbitrary fourth valuation along with the physical goods.
* For each known observer take a three-entry prefix of the five weakly ranked per-copy values. In a prefix cone all coordinates are nonnegative, the three selected coordinates are weakly decreasing and both unselected coordinates are bounded above by the third. All 60 prefixes are used; sorting three known agents gives binom(62,3) = 37,820 prefix multisets before the additional type symmetry. Agents within tied prefixes are still independent valuation variables. Ties and zero rows are covered.
* The nonzero Boolean indicators satisfying each root's inequalities generate its cone by superlevel decomposition. Proper homogeneous cuts cover both closed half-cones. On the sum-one slice a newly created vertex must cross a former edge. Its endpoints share three independent tight homogeneous normals, checked by fraction-free elimination. The second checker uses absence of any third vertex satisfying all the common equalities instead. Primitive rays are bounded by 4!·10⁴ = 240,000 for normals of absolute value at most 10. Crossing numerators are bounded by 2·240,000·12,000,000, safe in signed 64-bit arithmetic. The origin satisfies every homogeneous inequality.
* At a leaf, all deletion tests for all known observers are checked for **each** plan, at every ray. By linearity this proves them simultaneously for each row in the region. The primary validator tests the last-agent covering condition directly by count dominance. The second validator gives each type its own disjoint interval of physical positions, encodes each count as a prefix of that interval, and checks inclusion in the downward closure of offers. A count deletion means removing the last position of its type prefix, since the tested objects are counts. The actual physical-copy argument is the one in the preceding section.
* The byte stream starts with ASCII `OFFR`, one byte 5, five multiplicity bytes and a ranking-prefix length byte (3 for these files). A cut is byte 255, one observer index 0–2 and five signed normal components offset by 16, followed by both subtrees, nonnegative side first. A leaf is byte 0, a two-byte little-endian positive plan count and that many row-major 4×5 byte matrices. The parser rejects missing branches, invalid counts, insufficient coverage and trailing data. No third-party solver is trusted.

### Reproduction

Use Python 3.10+ (standard library) and a C++20 compiler. Do not reuse a directory of ordinary five-type certificates: the filenames coincide but the formats differ. The smoke run tests 22222 only and rejects eleven damaged variants.

    python3 -I -S run_offer.py --smoke
    python3 -I -S run_offer.py --out generated-offers --jobs 2
    python3 -I -S run_offer.py --verify-only generated-offers
    g++ -O3 -std=c++17 audit_offer.cpp -o audit_offer
    ./audit_offer --all generated-offers

Or compile everything directly, using a new output directory:

    g++ -O3 -std=c++20 build_offer.cpp -o build_offer
    g++ -O3 -std=c++20 verify_offer.cpp -o verify_offer
    mkdir generated-offers
    for m in 22222 61111 52111 43111 33211 42211 32221; do
        ./build_offer "$m" 3 "generated-offers/$m.bin" || exit 1
    done
    ./verify_offer generated-offers

For the seven file hashes, run `(cd generated-offers && sha256sum -c ../offer.sha256)`. Hash matches alone do not check the theorem. A single-file invocation checks one multiplicity only. The directory replay must succeed on all seven families. Plan counts include repetitions across leaves and **do not** count physical allocations or lower-bound their number in one instance.


### Reference run, prefix 3

| Type counts | Roots | Cuts | Leaves | Plans | Max family | Max depth | Bytes | Build s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 22222 | 337 | 11,313 | 11,650 | 75,118 | 17 | 32 | 1,616,512 | 1.853 |
| 32221 | 6,419 | 2,535,129 | 2,541,548 | 22,084,420 | 27 | 61 | 467,058,958 | 294.412 |
| 33211 | 9,564 | 2,286,825 | 2,296,389 | 18,228,059 | 25 | 59 | 387,458,133 | 227.514 |
| 42211 | 9,564 | 2,133,578 | 2,143,142 | 17,116,558 | 22 | 51 | 363,695,643 | 198.595 |
| 43111 | 6,419 | 7,467,605 | 7,474,024 | 55,411,844 | 18 | 51 | 1,182,932,198 | 563.843 |
| 52111 | 6,419 | 4,073,331 | 4,079,750 | 28,736,133 | 19 | 46 | 615,475,238 | 259.715 |
| 61111 | 1,637 | 618,781 | 620,418 | 4,081,745 | 14 | 42 | 87,827,632 | 24.815 |
| Total | 40,359 | 19,126,562 | 19,166,921 | 145,733,877 | 27 | 61 | 3,106,064,314 | 1570.747 |


Benchmark: Linux, GCC 14.2.0, Python 3.12.16. The last column sums per-file elapsed build times (some jobs overlapped); this is not a single wall-clock estimate. Allow at least 4 GB of free space. The primary directory replay with `run_offer.py --verify-only`, including compilation and hashing, took 93.6 s. The separately implemented `audit_offer --all` took 51.122 s after compilation. Both passed all seven multiplicities and agreed on the table. The smoke test also rejected all eleven damaged samples. These are internal checks, not external peer review or proof-assistant formalization. Timings may vary substantially by system.
