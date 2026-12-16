# Complete EFX₀ for four agents and ten goods: verified cases

The unrestricted four-agent, ten-good case is not resolved here.

**[Start with the dominant-singleton theorem](dominant-singletons/THEOREM.md)** for a short hand-proof route with small replay scripts. It covers every instance where each agent's favorite good is worth at least their second- and third-favorite goods combined, regardless of how the four favorites overlap. [One regular additive agent](one-regular/ONE_REGULAR.md) is another hand-proof entry point; the five-type case below requires a larger replay.

- **[A near-favorite anchor matching suffices](asymmetric-six/efx_hall3_theorem.md).** An eligible initial matching can be turned into complete EFX₀ by distributing the six residual goods and, after eliminating strict anchor-envy cycles, exchanging at most one of two specified pairs. Each agent gets at least one residual good. This is a sufficient condition, not an unrestricted result.
- **[Two common three-tier rows](asymmetric-six/efx_hall_tier_theorem.md).** Complete EFX₀ exists when two agents share the normalized 5/3/1 valuation row in the theorem and the other two have arbitrary nonnegative additive values. An independent exact replay covers this case, which need not satisfy the near-anchor condition.
- **[Fixed-anchor classification](asymmetric-six/efx_masks_classification.md).** For four prescribed anchors and six residual goods, under the stated dominance and deficit bounds, exactly 219 of the 4,096 labeled deficit graphs universally permit EFX₀ extension. The five minimal obstructions are verified with integer witnesses. Nine exact-rational proof replays verify the positive classes. This does not decide unrestricted EFX₀.
- **[Up to five common good types](five-types/REVIEW5.md).** Complete EFX₀ exists for arbitrary nonnegative real additive values when there are at most five good types (copies within a type have equal value for each agent, but agents may disagree with one another). All seven multiplicities of five types were regenerated and replayed with two independent exact C++ verifiers. The generated certificates require about 2.6 GB; the repository ships only the sources and regeneration instructions.
- **[Only three agents need the five-type structure](five-types/OFFER_LEMMA.md).** A stronger exact result: three agents must be additive and share at most five types. The fourth agent may have arbitrary normalized monotone preferences, even distinguishing every physical copy. The allocation may depend on those preferences. Two standalone verifiers cover all seven multiplicities.
- **[A condition on the values, with no restriction on good types](FLOOR.md).** A separate hand proof covers all profiles satisfying an explicit floor test per agent. For instance, it covers all profiles where each agent values every triple at least as much as any singleton, even if all ten goods are different. `verify_floor.py` provides diagnostic tests, not a premise of the proof.
- **[Up to four types, lighter Python reproduction](REVIEW.md).** An earlier source-only proof is retained for a smaller independent replay.
- **[Adding one to four bottom-layer goods](bottom-layer/README.md).** An existing four-agent EFX₀ allocation can be extended without breaking old bundles or reducing utilities if three agents rank the new goods below the old goods. The fourth need not share that ordering.
- **[One secretive agent](SECRETIVE.md).** A separate theorem: for n≥3, a fixed partition that works whichever block the secretive agent takes is guaranteed exactly for m≤n+2. This is not an ordinary EFX₀ counterexample.

- **[Two unrestricted agents and a triple–pair test](PAIRS.md).** For $n$ agents and $3n-2$ goods, only $n-2$ agents need to value each triple at least as much as every disjoint pair. The other two can have arbitrary normalized monotone valuations. A self-contained hand proof applies to four agents and ten goods without common item types.

- **[One regular additive agent is enough](one-regular/ONE_REGULAR.md).** Four agents and ten goods, with only one agent required to value any three goods at least as much as any two. The other three can have arbitrary nonnegative additive preferences, including a shared favorite. Complete EFX₀ follows by a self-contained hand proof.

- **[Two agents sharing a pair-dominating good are enough](two-cap/TWO_CAP.md).** The other two may have arbitrary nonnegative additive preferences. Complete EFX₀ is guaranteed; unlike in the three-row theorem, the shared good cannot always be allocated alone. Includes an [independent audit and replay](two-cap/AUDIT.md).

- **[Only three agents need the same pair-dominating good](three-cap/THREE_CAP.md).** The fourth can have arbitrary nonnegative additive preferences. The good can be allocated alone to one of the three; a counterexample shows that two such rows do not guarantee that singleton conclusion. Includes an [independent audit and replay](three-cap/AUDIT.md).

- **[Two favorite labels, two rows per label](two-pair-cover/TWO_PAIR_COVER.md).** Complete EFX₀ exists if each row's favorite singleton is one of two designated labels, two rows per label, and each favorite covers every pair outside the two labels. Includes an [independent audit and replay](two-pair-cover/AUDIT.md).

- **[Favorites split three-to-one with one flexible row](one-flexible-y/THEOREM.md).** Each favorite must cover every pair outside the two favorite labels. Just one of the three agents sharing a favorite must also value the other favorite paired with any residual good at least as much. Includes an [independent audit and exact local replay](one-flexible-y/AUDIT.md).

- **[A two-companion extension](two-companion/THEOREM.md).** In a three-to-one favorite split, a weaker flexibility test suffices if no two disjoint minimal charges leave a residual good unused. This restricted theorem needs no separate pair cap; [audit and stress tests](two-companion/AUDIT.md).

- **[A shared supporter for small charge pairs](two-companion/SHARED-X.md).** In a three-to-one favorite split with residual pair caps, a common supporter among the three majority agents suffices under the stated small-pair condition, without any companion inequality.

- **[Distinct favorite goods](DISTINCT-FAVORITES.md).** A matching of favorite goods lifts residual EFX₀ without any pair-value cap, giving existence through 13 goods for four additive agents.

- **[A common good dominating every residual pair](COMMON-DOMINANT.md).** Complete EFX₀ exists for four agents and ten goods if for every agent the same good is worth at least any two other goods together. This hand proof handles ties and zeroes, and keeps that good as a singleton without imposing who receives it.

Under EFX₀, removing **any** one good from another agent's bundle, including a zero-valued good, eliminates envy. Every result above has a self-contained review entry. These AI-assisted research notes have not undergone external peer review. No priority claim is made.

### Six-good directed no-envy lemma

[Complete EFX₀ plus one designated no-envy direction](asymmetric-six/efx_six_good_asymmetric_slack.md) holds for four additive agents and six goods. Two independently generated exact QF_LRA encodings were replayed with Z3; see the [audit](asymmetric-six/efx_six_good_asymmetric_independent_audit.md). This implies a restricted ten-good case, not the unrestricted conjecture.

[Two directed no-envy conditions](asymmetric-six/efx_six_good_two_directed.md) are also possible unless they are opposite directions on the same pair. See the [independent replay](asymmetric-six/efx_six_good_two_directed_independent_audit.md) and the restricted ten-good extension.

The six-good **one-edge** proof also has an [independently audited proof-trace checker](asymmetric-six/efx_six_good_noenvy_certificate.md). Regenerating the trace requires Z3; checking a supplied trace needs only Python's standard library. The two-edge result still uses exact solver replay.
