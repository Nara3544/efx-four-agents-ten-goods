# A two-companion extension for the no-small-charge case

## Statement

Four agents A,B,C,D have nonnegative additive values for a finite set of goods. The distinct labels x and y are favorite singletons of A,B,C and of D, respectively. Let N be the remaining n≥2 labels and H_i the favorite value of row i. A charge is a subset of N worth strictly above H_i in at least one row; minimality is by inclusion over the combined four rows. Assume:

1. No two disjoint minimal charges together have at most n−1 labels.
2. For one of the first three rows, called A, A(y)+A(p)+A(q)≥H_A for every two distinct p,q∈N.

Then there is a complete EFX₀ allocation, with x a singleton. In particular, n=8 gives the 4-agent, 10-good case. The second condition is equivalent to testing A's two least valuable residual labels. This is a conditional result, not the general 4-by-10 theorem. There is **no separate residual-pair cap** and no matching-number hypothesis: the proof uses only the two stated conditions.

## Normalization, trims, and a cut

Normalize every nonzero row by its favorite to make H_i=1. A zero row can be replaced by a unit value on its designated top label and zero elsewhere; if it is A, additionally set its value of y to 1. This preserves both conditions: no new residual charge is introduced, and A's assumed two-companion inequality is preserved. Restoring a zero row afterward cannot violate EFX₀.

For a nonempty S let ρ_i(S) be the maximum value in row i after deleting any one good of S. A singleton has trim value zero. Every singleton has value at most 1 in all rows, and all trims of a minimal charge have value at most 1 in every row. Say that a row accepts a side of a two-way cut if its full value covers all trims of the other side.

Write w(S)=max{B(S),C(S)}. Split N into two nonempty sides Y,Z, maximizing the lesser w-value, and then the smallest cardinality among minimizing sides. It is a self-EFX₀ cut for w: if, for example, w(Y−p)>w(Z), move p to Z. The trimmed Y stays nonempty. The new minimum either improves or stays at w(Z) with only the enlarged Z minimizing, contradicting maximality in either case. Thus w(Z)≥w(Y−p) for all p∈Y, and vice versa.

All trims of both sides have w-value at most 1. Otherwise such a trim and the opposite full side each contain a minimal charge, disjoint with total size at most n−1, contrary to condition 1.

## Branch 1: neither A nor D sees a high trim

If A and D also value every cut trim at most 1, give x to A and y to D, both as singletons. Assign Y,Z to B,C with both accepting their side. Each row accepts at least its favorite side by nonnegativity. Each side is accepted by a row attaining w on it by self-EFX₀ of the cut. These two claims give a distinct-row matching for the two sides: if the same row were the only candidate on both sides, the other would accept neither. The x,y owners cover all residual trims, and the cut owners see only empty trims from the singletons.

## Branch 2: a high trim forces one minimal charge

Otherwise name the offending side Y and take a globally inclusion-minimal charge T inside the offending trim. Since all Y trims are capped for B,C, only A or D can support T. Put U=N−T. Its cardinality is at least two: it contains the nonempty Z and at least the omitted label of Y. Every trim of U has value at most 1 in every row, else a minimal charge inside such a trim together with T is a prohibited pair. Let j∈{B,C} attain w on Z; then j(U)≥j(Z)=w(Z)≥w(T)≥j(T). Here T lies inside the indicated trim of Y and w is monotone. Let k be the other row among B,C.

If A(T)>1, allocate A:T, D:y, j:U, k:x. A covers the trims of U, D and k cover both residual blocks' trims at 1, j covers T even in full, and x,y as singletons expose no good. Otherwise D(T)>1 and A(T)≤1. Write M=ρ_A(U).
- If A(T)≥M, allocate the same four blocks to the same owners. A's displayed inequality replaces the preceding argument that A exceeds 1, and the other comparisons are unchanged.
- If A(T)<M and A(y)≥M, allocate A:y, D:T, j:U, k:x. A covers trims of U by hypothesis and trims of T since ρ_A(T)≤A(T)<M≤A(y). D and k have value at least 1, covering the globally capped residual trims. Row j covers T even in full.
- The remaining case is M>max{A(T),A(y)}. Take p∈U so that Q=U−p has A(Q)=M. The set Q is nonempty, and A(Q)≥A(p) because another trim of U, deleting some label distinct from p, contains p. Also A(Q)≤1, as Q is a trim of U, and A(T)≤1 by this branch. Keep C:x; let B take a favorite of T,Q,{y,p}. If B takes T, give A:Q and D:{y,p}; if B takes Q, give A:{y,p} and D:T; if B takes {y,p}, give A:Q and D:T.

In the last menu, B's favorite covers all competing trims, including the empty trim of x. Row C reaches 1; row D always reaches at least 1, whether receiving T or {y,p}. Each of these two rows sees only globally capped residual trims of T and Q and singletons (or the empty set). When A takes Q, its value is greater than A(T) and A(y), and at least A(p); this covers every other trim. When A takes {y,p}, each other nontrivial trim deletes some q from S∈{T,Q}. Since p is outside both S and A(S)≤1,
A(S−q) = A(S)−A(q) ≤ 1−A(q) ≤ A(y)+A(p).
The second inequality is exactly condition 2 for distinct p,q. The only other trim is empty. This verifies every row and closes all branches.

All inequalities distinguish weak acceptance from strictly charging a set. Every trim is considered, including deletion of zero-valued goods. No step assumes uniqueness of a favorite or strict pair caps.

## Example beyond full one-flexibility

Use ten goods, with A's x,y values 100 and 60 and every residual worth 20. In B and C use x=100,y=1 and eight residual values of 20. In D use x=0,y=100, with a designated residual triple T worth 34 per label and the other five residuals worth 1 per label. The only globally minimal charge smaller than six labels is T; consequently two disjoint minimal charges cannot use at most seven labels. No X row has even one y-pair reaching its favorite, but A(y)+20+20=100. With p any residual outside T and Q the other four residuals, the displayed menu gives (A:{y,p},B:Q,C:{x},D:T). Their own values are (80,80,100,102), while their row-wise highest competing trims are (60,40,60,100). This exercises the final menu in which the A recipient of y+p does not reach her favorite.

Status: self-checked paper proof 2026-12-16; independent audit requested before any publication.