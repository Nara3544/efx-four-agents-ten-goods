# Complete EFX₀ for four agents, ten goods, and at most four good types

This computer-assisted result proves that a **complete EFX₀ allocation exists** when four agents must divide ten indivisible goods of at most four types. Each agent assigns an arbitrary nonnegative real value to each type, additively, and values every copy within that type equally. Different agents can disagree about any type. Under EFX₀, deleting any one good from another agent's bundle, even a zero-valued good, removes envy.

All nine type multiplicities have been checked, including `(3,3,2,2)`, which timed out in a prior public run. The checker verifies coverage of real-valued profiles, including zero values and ties; it does not sample profiles.

[Review the theorem, proof, replay commands, and audit checklist](REVIEW.md).

**Limits:** The unrestricted four-agent, ten-good case is not resolved by this result. This research note and its AI-assisted code have not undergone external peer review or full Lean formalization. No priority claim is made.

## Separate theorem: one secretive agent

[Sharp threshold for secretive EFX₀](SECRETIVE.md): for n≥3 an allocation partition that works whichever block one unknown agent takes is guaranteed exactly for m≤n+2. This is a separate theorem, not a disproof of ordinary EFX₀. See its proof for the monotone-valuation positive result and additive counterexamples.
