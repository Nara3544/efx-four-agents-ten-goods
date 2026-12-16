# One flexible row suffices in a 3+1 favorite pattern

## Statement

There are four nonnegative additive valuations on ten labelled goods. Let x be a favorite singleton of A,B,C, and y a favorite singleton of D, with x≠y. Write N for the other eight goods and X={A,B,C}. Suppose:
1. For **all four** rows, every pair from N is worth at most that row's favorite singleton.
2. For **one** row in X, called A, every pair {y,p} with p∈N is worth at least A's favorite x.

Then there is a complete EFX₀ allocation. This means each owner weakly prefers her block to every other block after the deletion of any one good from that block, including any zero-valued good. Neither x nor y is required to be alone. This is not the unrestricted theorem.

For the special case of weak-safe matching number two, condition 1 follows automatically from condition 2. A safe pair for a row is one worth at least its favorite. If some X row has a safe pair in N, also use another X row with a padded x and D with a padded y, all disjoint. If D has a safe pair in N, use A with y plus a fresh item and B with x plus a different fresh item, again producing three disjoint safe pairs with distinct owners. No ranking assumption is imposed on D's x relative to N.

## Notation and cut fact

Normalize by each row's own favorite so that it is worth 1. If the favorite had value zero the row was identically zero; replace by a row worth 1 on its designated favorite, also 1 on y if the row was A, and zero elsewhere. This preserves the assumptions, and restoring the original zero row cannot cause a violation. A row name also denotes its normalized valuation. Write S+p for adjoining a label p, S−p for deleting it, and ρᵢ(S) for the highest value of any single-deletion trim of a nonempty S in row i. All singletons are worth at most 1 in every normalized row.

Two consequences of flexibility:
- A(y)≥A(p) for every p∈N: choose a distinct q∈N and compare A(p+q)≤1≤A(y+q).
- If a nonempty residual set T has A(T)≤1, then ρ_A(T)≤A(y): for each p∈T, A(T−p)≤1−A(p)≤A(y).

A charge is a subset of N worth strictly more than 1 to at least one row. Minimality is by inclusion globally over all four rows. A supporter of a charge is a row valuing it strictly above 1. Each minimal charge has at least three labels and has all trims worth at most 1 to everyone. Call a pair of disjoint minimal charges **small** if they use at most seven labels together.

For any monotone nonnegative w on N vanishing at the empty set, a self-EFX cut is a split into two nonempty sides each worth at least the w-value of every trim of the opposite side. Maximize the lesser side's w-value, and then maximize the least cardinality among minimizing sides. A violating trim would strictly beat the current minimum. Moving the deleted good to the lower side either improves the minimum or leaves only that side minimizing with greater cardinality. Neither side becomes empty since a violating trim beats a nonnegative value. This proves existence. A constrained application below checks admissibility separately.

## 1. No small pair

Use a self-EFX cut Y,Z for **w=max(B,C)**. All trims have w≤1, for otherwise a violating trim above 1 and the opposite side would both contain minimal charges, forming a small pair. If A,D also see no trim above 1, give them x,y respectively. B,C can be assigned opposite sides they accept: each row accepts its favorite and each side is accepted by a row attaining w there, by the cut inequality. These two facts give the two-row matching.

Otherwise some trim, say of Y, contains a minimal charge T. Only A or D can support T because w on Y's trims is at most 1. Put U=N−T. All trims of U are capped by 1 for everyone, since a charge in a trim of U would give a small pair with T. A row j∈{B,C} attaining w on Z satisfies j(U)≥j(Z)=w(Z)≥w(T)≥j(T).

If A supports T, give T to A, U to j, y alone to D, and x alone to the other of B,C. If A does not support T, D supports T and A(y) covers all trims of T by flexibility. If A(y) covers the trims of U too, give T to D, U to j, y to A and x to the other of B,C. Only singleton top blocks are exposed in either case.

In the remaining case some trim Q=U−p is worth more than A(y) to A. Let B choose a favorite among T,Q,y+p, with C keeping x alone.
- If B chooses T, give A the set Q and D the pair y+p.
- If B chooses Q, give A the pair y+p and D the set T.
- If B chooses y+p, give A the set Q and D the set T.

A with Q covers the trims of T at her y value and both singletons y,p; A with y+p reaches 1. D always reaches 1, all displayed trims are at most 1, and B's favorite beats the competing trims. This closes the no-small-pair case.

## 2. Small pairs with distinct supporters

If both supporters belong to X, assign them the charges, x to the other X row and y to D, giving the one or two spare labels in N to the two top blocks at most one apiece. If D and one of B,C are distinct supporters, assign them their charges, y plus one spare to A, and x with the remaining spare, if any, to the last X row. Every owner reaches 1 and all trims are capped.

Thus only a pair supported by A,D remains. If they use seven labels, write S,R for the two sets, supported by A,D respectively, and p for the spare. C takes x. Let B choose a favorite among S,R,y+p. Give A,D their supported sets when available, replacing a displaced set by y+p; both y+p and their supported sets reach 1. This works by minimality.

It remains to handle small pairs supported by A,D that are disjoint triples. The direct cases above are assumed excluded. This assumption is about **all** small pairs, not just a selected one.

### 2a. Two charged triples and two spares

Choose disjoint triples S,R in N with A(S)>1 and D(R)>1 maximizing A(S)+D(R). Write p,q for the other two labels. Every charged triple is globally minimal by the residual pair cap. Thus
ρ_A(S+e)=A(S), ρ_D(R+e)=D(R) for either e∈{p,q}, since a strict improvement could replace one triple leaving the other eligible.

Every trim of S+e and R+e is capped by 1 for B,C. Indeed, if either row charged such a triple, it and the opposite disjoint charged triple would be one of the direct cases already handled. If any of B,C reaches 1 with y+p or y+q, give that row the indicated pair and the other X row among B,C the pair formed by x and the remaining spare, keeping A:S and D:R. This works since every owner reaches 1 and all trims are residual pairs or singletons. Hence we may assume both B,C value each of those mixed pairs below 1.

For the menus below C keeps x and B chooses among the other three blocks, except in explicit fixed allocations. A and D can always take y with at least one companion and reach 1. Call an owner among A,D **weak** if its designated triple fails to cover a trim of y+p+q. If neither is weak, use S,R,y+p+q. A,D retain their respective designated triples where available, taking the y-block if displaced. The y-block's trims are covered by C as just proved, and by the nonweak condition where needed.

Suppose an owner J∈{A,D} is weak. Let I be the other, and denote their designated triples by R_J and S_I respectively. Name the spares so J(q)≥J(p), hence J(y+q)>J(R_J)=ρ_J(R_J+p). A violating trim must contain y since the residual pair is capped. The following two tests apply in either orientation:

1. If I(S_I)≥ρ_I(R_J+p), use S_I, R_J+p, y+q. If B takes y+q, I takes S_I and J takes R_J+p. If B takes R_J+p, I takes S_I and J takes y+q. If B takes S_I, let I take y+q if it covers ρ_I(R_J+p), leaving the four-set to J; otherwise I takes the four-set, worth more than I(y+q)≥1, and J takes y+q. Every owner other than B reaches 1, and any high trim of the four-set is covered by the tests.
2. If I(R_J)≥I(S_I) and J(R_J)≥ρ_J(S_I+p), use S_I+p, R_J, y+q. If B takes y+q, give I the four-set and J the triple. If B takes the four-set, give I the triple and J the pair. If B takes the triple, give I the four-set and J the pair. This works since I(R_J)≥I(S_I)=ρ_I(S_I+p) and J(y+q)>J(R_J)≥ρ_J(S_I+p).

If both rows are weak and test 1 fails in each orientation, the result would be strict improvements for each row to a triple in the other row's designated set plus that other row's less valuable spare. If the less valuable spares differ these triples are disjoint. If they coincide and both improvements use that spare, replace it in either one by the other spare, which is weakly more valuable for that receiving row (it was the less valuable spare for both). Thus both improvements can be realized at once, preserving eligibility and contradicting maximality.

Now J is weak and I is not, with test 1 failing. If I(R_J)>I(S_I), then J(R_J)≥ρ_J(S_I+p), for otherwise the simultaneous improvements obtained by taking R_J for I and a better triple in S_I+p for J contradict maximality. Test 2 applies. If I=D, every triple using p in R_J+p is worth at most D(y+p)≤D(S_I) because D(y)=1 covers any residual pair and D is not weak. Hence test 1 can fail only with I(R_J)>I(S_I), already handled.

### 2b. A residual pair may exceed A(y)

The surviving orientation is J=D weak, I=A not weak, with D(q)≥D(p). We have
A(R)≤A(S)<ρ_A(R+p).
Thus some r∈R yields V=(R−r)+p with A(V)>A(S). In particular A(r)<A(p), so
ρ_A(S+r)≤ρ_A(S+p)=A(S)=ρ_A(S+q).
The first inequality follows by comparing each triple after reducing p's value to that of r. We also have
D(R)≥ρ_D(S+r),  D(R)≥ρ_D(S+q)≥ρ_D(S+p).
Indeed S+r and S+q are each disjoint from V; if either had a better triple for D, this would contradict maximality with A taking V. The last inequality uses D(q)≥D(p). Finally C covers the trims of S+r at 1: a C-charged triple there, together with the disjoint A-charged V, would be a direct case.

**First trial.** Give A the block S+p, C the singleton x, and let B take a favorite between R and y+q, with D taking the other. D covers S+p in the trim sense whether receiving R or y+q. A and C cover all competing trims. This works if B's favorite covers ρ_B(S+p). Otherwise,
max{B(R), B(y+q)} < ρ_B(S+p).                                            (a)

**Second trial.** Give D the block y+q, C the singleton x, and let B take a favorite between S+r and V, with A taking the other. The A and D inequalities above cover the only possible high trims, and C also covers them. This works if B's favorite covers the exposed y and q. Otherwise,
max{B(S+r),B(V)} < max{B(y),B(q)}.                                      (b)

If B(q)≥B(y), give B the block S+q, A the triple V, D the pair y+r and C the singleton x. Agent B covers V in full, y and r by (b), and A covers the trims of S+q because A(V)>A(S)=ρ_A(S+q). Also D(y+r)≥D(R) since y dominates the pair R−r in D's row, so D covers the trims of S+q. C does so by Section 2a. All remaining comparisons are to residual pairs or singletons, covered by A,D,C.

If B(y)>B(q), then B(S)≤B(S+r)<B(y). In (a), a trim of S+p beating B(y+q) must contain p, with two items of S worth strictly less than B(y) together, so B(p)>B(q). Give B the pair y+p, A the four-set S+q, D the triple R and C the singleton x. B covers R and ρ_B(S+q) because B(y+p)≥ρ_B(S+p)>B(R) by B(y)>B(S) and (a), and ρ_B(S+p)≥ρ_B(S+q) by B(p)>B(q). D and C cover the trims of S+q by the preceding bounds, and A reaches 1. This finishes the distinct-supporter case.

## 3. Only a single supporter for each small pair

Assume small pairs exist but none admits distinct supporting owners. Thus each small pair has a common unique supporter (possibly different for different pairs). Fix a pair with supporter r. Partition N into two sides W,V requiring each to contain a minimal charge supported by r, feasible by the chosen pair. Take the same two-criterion maximum for r's valuation. This is a self-EFX cut: a violating trim beats the opposite side and so exceeds 1. A minimal charge inside that trim forms a small pair with the opposite side's r-supported charge. It must therefore be supported by r and the improving transfer is admissible.

Each side is worth more than 1 to r. The sizes are 3+5 or 4+4. Every triple within a side of size at least four is worth at most 1 to every row other than r: otherwise it would form a small pair with the charge on the opposite side of size at most four. On sides of size three the trims are already capped by the pair hypothesis.

If some row s≠r values any trim above 1, that trim must be a four-set Q=W−p on a five-set side, leaving a triple V. Give s the four-set and r the triple. Agent r covers trims of Q by self-EFX against W; everyone else covers them at 1 by the triple observation. If {r,s}≠{A,D}, give the other two rows x and y with spare p as in the first paragraph of Section 2. Suppose instead {r,s}={A,D}. C takes x, B chooses a favorite of Q,V,y+p.
- If B chooses y+p, r takes V and s takes Q.
- If B chooses Q, r takes V and s takes y+p.
- If B chooses V, r takes y+p if it covers ρᵣ(Q), leaving Q to s. Otherwise r takes Q (worth more than r(y+p)≥1) and s takes y+p.

Only r could have a trim of Q exceeding 1, and each assignment covers it when required. All nonchoosers reach 1, and B can choose freely.

Now assume every row other than r covers the trims of both sides at 1. If r∈X, give D y and one other X row x as singletons. The last X row chooses a favorite side and r takes the other by self-EFX.

Finally suppose r=D. If B covers all side trims at B(y), give B the singleton y, C the singleton x, A a favorite side and D the other. Otherwise take Q=W−p attaining B's highest trim value over the two sides W,V, naming the sides accordingly. Assign B the block Q, A the pair y+p, C the singleton x and D the block V. Agent B covers the trims of V by choice, y since B(Q)>B(y), and p since W has at least three items and another trim of W contains p. Agent D covers Q by self-EFX and reaches more than 1; A and C reach 1 and cover every residual trim. Thus this is complete EFX₀ as well. ∎

## Scope and checks

This result assumes a flexible row, not merely one eligible pair y+p, and all four residual pair bounds. It makes no claim about profiles without such a row. The proof does not require the same x or y recipient throughout. The examples X=(10,8,3×8), D=(1,10,4×8) and X=(10,9,2×8), D=(1,10,4×8) both satisfy the theorem. In the former y cannot be held alone by anyone; in the latter y cannot be held in a mixed pair by an X row. 
