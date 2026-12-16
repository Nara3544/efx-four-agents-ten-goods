# Independent audit of the rational proof kernel for six-good directed EFX₀

**Verdict: PASS.** The fixed one-edge theorem's QF_LRA obstruction is refuted by a proof trace independently replayed with the inspected Python standard-library-only kernel. `libz3` is used to regenerate the candidate trace, not to verify it. This is a small trusted Python proof kernel, not a Lean proof, and does not independently certify the separate multi-edge claims. No public repository action was taken by this audit.

## Reproducible full replay

I streamed the exact saved exporter output through Python kernel, an independent raw SHA-256 computation and deterministic Gzip. Exit code 0. Independent outputs:

- JSON digest: `05f5aba07c2723944bd7449d368a75966d13ddfb67e20a9b4177a44fc4804d8d`.
- Gzip with `gzip -n -9`: 827,162 bytes, digest `74d2c710142ffd1fc2626f0666a5b9a5aa0168d6ce61c53cf1fecc16ccfcbf14`.
- Checker file SHA-256 `560e7c5a13deb3d660049cdaa76ff55c632692b7fc87123dbd9d9582bd76e79e`.
- 73,927 DAG nodes, 57,576 proof-rule nodes: 528 asserted, 713 hypothesis, 2,781 theory, 45,099 unit resolution, 3,325 hypothesis discharge, 2,062 rewrite, 1,020 transitivity, 1,019 congruence, 1,028 modus ponens, 1 not-or-elimination.

Candidate exporter and verification commands are in `efx_six_good_noenvy_certificate.md`. The checker sees only JSON. Generator AST symbol naming, hidden theory coefficients, solver tags, model or result code are not accepted as evidence. Matching checksums identify artifacts; the theory is established by successful replay.

## Soundness inspection

### Typing, arithmetic terms, and input leaves

The JSON DAG is a list of two-field records; every nonliteral argument must be an exact nonnegative integer pointing backward, and arguments are sorted as real/Boolean/proof. Rejecting `bool` as an index is explicit (`type(x) is int`). Real variable IDs are exactly 0 through 23. Numeric strings pass through exact `Fraction`; no floats enter inference. The `to_real` wrapper is identity in this custom real-only certificate language, not an imported integer-rounding or discreteness axiom. Unsupported evaluation such as variable×variable fails even in otherwise unused nodes. The positional congruence code treats real and Boolean equality separately; no binders or unverified uninterpreted operators are admitted.

I independently constructed the input clauses by nested choices of each labeled recipient's set, rather than looping assignments, and generated every rival deletion by combinations. Its canonical set equals the checker's basis exactly: 24 positivity literals + 4 row sums + 5 adjacent B-order comparisons + 1,560 distinct failure clauses = **1,593**. Each allocation clause uses strict failure of at least one of the ordinary deletion comparisons or the full B→A comparison. Singleton deletions may be omitted from these obstruction clauses because their strict failure is impossible on the positive domain. This basis proves the sorted normalized obstruction only; the separate density and scaling argument is still required to obtain the nonnegative theorem.

### Proof rules and contexts

Invariant: a recorded Boolean conclusion holds under the fixed regenerated basis and the finite set of temporary Boolean hypotheses attached to the record.

- Asserted leaves require literal canonical membership in the basis and no parents. Hypothesis leaves add their sole exact formula. Union of premise contexts is sound for every subsequent multi-premise inference.
- Unit resolution checks a proved unit against exact complementation in the starting disjunction and verifies the exact remaining alternatives. Flattening/idempotence and Boolean constants preserve meaning. Discharge can conclude only true, or a clause containing all negations of a checked contradiction's tracked hypotheses. Discharging an empty context is safe, since then the fixed basis was already contradictory; discharging a nonempty context does not discard any missing condition.
- Rewrites are accepted only by identical semantic normal forms or independently refuted negations in both directions (for Boolean rewrites). No proof rule infers a real equality from a mere Boolean equality without sorted checks. Equality orientation is harmless; positive normalization of inequality elimination rows preserves strictness. Transitivity matches its middle term and sort. Congruence checks exact child equality witnesses or identical child normal forms one position at a time. Boolean modus ponens uses a proved equality and its proved left proposition. Not-or-elimination requires that the negative of the desired proposition is a disjunct of the negated clause.
- Final node must prove literal canonical false and track no hypotheses. Ghost nodes cannot evade checking: typing visits all nodes and replay evaluates all real and Boolean expressions and checks all proof rules. A malformed trace can raise an unhandled defensive exception rather than print a custom message; it still does not accept.

### Strict linear entailment

Canonical negation of (a·x+c≥0) is (−a·x−c>0), and canonical negation of (>0) is opposite weak. Real equalities expand into two opposite weak halfspaces, real disequalities into a union of two strict halfspaces. Boolean equivalence uses both equal-truth branches and its negation uses both different-truth branches. The checker conjoins premises with the negated conclusion; DNF branch distribution is checked explicitly. Each branch must refute through exact rational constant signs and Fourier–Motzkin.

Every opposite-sign combination uses positive rational multipliers and preserves strictness if either input is strict. Replacing duplicate normalized inequalities by their stronger strict variant is sound. An infeasible constant is negative for a weak inequality and nonpositive for a strict one. Dropping rows for a one-sided eliminated variable is sound over unbounded reals. In fact soundness of claiming UNSAT only requires that each produced row follows from prior rows; conservative dropping cannot produce a spurious contradiction. Resource-limit checks fail closed instead of treating exhaustion as infeasibility. A feasible branch never certifies a theory node.

## Independent executable tests

Run `efx_six_good_noenvy_kernel_independent_tests.py` alongside the kernel. It independently regenerated 1,593 basis formulas, rejected 15 additional malformed/unsupported local derivations (including strict-versus-weak strengthening, false rewrites, missing discharge, wrong modus ponens, nonpositional congruence, wrong transitivity, nonmatching resolution, invalid not-or elimination, and malicious/ill-typed syntax), and matched an independent exact two-coordinate interval checker on 2,300 seeded rational strict/mixed systems. Additional tests use (3x=1), avoid treating rationals as integers, and exercise its infeasible strict analogue. The supplied eight original negative tests and four boundary sign fixtures also passed when replayed independently. No assumption of trusted Z3 theorem proving was needed during verification.

**Recommended public wording:** “An exact rational proof trace is generated with Z3 and verified by a separate Python standard-library checker against independently regenerated premises; the checker itself has no Z3 dependency.” A distributed proof trace can be verified without Z3. Running from source only and recreating that trace requires Z3 for the regeneration step.
