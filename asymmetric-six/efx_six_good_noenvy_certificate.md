# Directed six-good theorem: proof trace export and independent replay

2026-12-16. Scope: the UNSAT claim for complete nonnegative-additive EFX₀ on six labels for four rows, with one directed no-envy B→A. The combinatorial reduction, density extension, quantitative slack, four-anchor consequence and independent sharpness review are in efx_six_good_asymmetric_independent_audit.md. This trace proves only the positive, independently normalized and weakly sorted real reduction. It does not claim unrestricted ten-good EFX₀.

## Tools and evidence

- Candidate trace exporter: efx_six_good_noenvy_export.py. It uses libz3 4.13.3.0 to solve and serializes the proof DAG from the AST C API. The exporter is **untrusted for deduction**. Unknown/timeout or no proof cannot certify the theorem.
- Checker: efx_six_good_noenvy_kernel.py. It imports only Python stdlib. It does **not** load Z3, call a solver, trust a Z3 result code, trust a hash, or assume that all Z3 proof nodes are sound. It independently regenerates the complete 24-variable input and every one of the 1,560 allocation-obstruction clauses. It then verifies all nodes and insists on an unconditional false root.
- Negative and strictness tests: efx_six_good_noenvy_kernel_tests.py. Eight invalid traces were rejected (unknown rule, false asserted leaf, undischarged false hypothesis, false arithmetic lemma, cycle, ill-typed AST, undeclared variable, nonlinear arithmetic). Four sign tests distinguish x≥0 and x≤0 from variants with one or both strict.

## Commands

Place the three .py tools in a local directory and run:

```sh
python3 efx_six_good_noenvy_export.py | gzip -n -9 > six_good_noenvy.proof.json.gz
gzip -dc six_good_noenvy.proof.json.gz | python3 efx_six_good_noenvy_kernel.py
python3 efx_six_good_noenvy_kernel_tests.py
```

Use Bash `set -o pipefail` to propagate any pipeline failure. The default exporter timeout is 120,000 ms; set `MS=240000` if needed. An exported JSON DAG can be redistributed directly or as a Gzip archive. An independent verifier then only needs Python, the checker, and compressed trace, not libz3. Exporter emits JSON only on stdout; solver info is on stderr. With the checked libz3 build on the audit environment the same graph reappeared on repeats; different versions can emit different equally valid traces or unsupported proof rules.

The final strictly typed kernel returned PASS end-to-end in 34 seconds wall time. The recovered DAG has 73,927 nodes total, including 57,576 proof-rule nodes: 528 checked input leaves, 713 hypotheses, 2,781 arithmetic lemmas, 2,062 rewrites, 1,019 congruences, 1,020 transitivity steps, 1,028 modus ponens steps, 45,099 unit resolutions, 3,325 hypothesis discharges, and 1 not-or elimination. Digest for the JSON file including its final newline: 05f5aba07c2723944bd7449d368a75966d13ddfb67e20a9b4177a44fc4804d8d. The deterministic gzip -n -9 archive is 827,162 bytes. Its digest is 74d2c710142ffd1fc2626f0666a5b9a5aa0168d6ce61c53cf1fecc16ccfcbf14. These hashes identify the audited trace, not its validity.

## What the kernel checks

The parser admits exactly real arithmetic over 24 declared variables, rational numbers, real-valued +/−/constant multiplication, and the stated Boolean connectives/equalities. The `to_real` wrapper is interpreted as identity on rational-valued real expressions; no claim about the integer domain is imported. All dependencies must point backward. Every node is sorted as a real expression, Boolean formula, or proof; Boolean/real congruence is binder-free and checked positionally against proven child equalities. Unknown tags, unsupported local expressions, nonlinear forms, ill-typed operators, and malformed premises fail closed.

The prover judgment means “this output follows from the regenerated input together with this finite set of temporary hypotheses.” Structural inferences combine the exact union of parent hypotheses. The input rule checks canonical membership; hypotheses introduce one exact canonical formula. A conflict lemma may discharge a contradiction only into a clause containing the negation of every tracked temporary hypothesis (a tautological true is allowed). Unit resolution matches each proved unit against a complement in the original disjunction, then checks the exact leftover clause. The root must be false with no temporary hypothesis. Hence an incorrect subproof cannot be bypassed using a false lemma or unexplained asserted leaf.

Arithmetic formulas use linear-vectors with exact `Fraction` coefficients and explicit strictness. Local theory lemmas (including arithmetic rewrites) are checked by reducing the exact negation of the inference to finite disjunctive normal form and refuting every branch via Fourier–Motzkin. Equalities expand to paired nonstrict inequalities; disequalities branch into the two strict signs. Combining positive and negative rows uses strictly positive rational multipliers, so the resulting row is strict if either input is strict. Infeasible constants are c < 0 for c ≥ 0 and c ≤ 0 for c > 0. One-sided variables are eliminated by discarding only their involving rows; over the reals some value always satisfies finitely many one-sided bounds, so this operation preserves feasibility. This checker does not use any floating-point value or a solver-generated Farkas weight. Algebraic canonicalization interprets opposite strict/weak signs exactly and does not delete zero-valued bundles at the proof level.

An independent reviewer should inspect these rules and replay the trace before external publication. This is not Lean-formalized and does not establish priority, novelty, or the general 4×10 result.