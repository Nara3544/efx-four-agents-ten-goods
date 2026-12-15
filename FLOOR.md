# A residual-floor test for complete EFX₀ at 2n+2 goods

Let n≥2 and m=2n+2. Valuations are nonnegative and additive. For each
agent, independently, write A for her largest singleton value, and
a≥b≥c≥d≥e≥f for the values of her six least valuable goods. Define

    L = min{max(d+e+f, a+b), max(b+e+f, a+c), max(a+e+f, b+c),
            max(b+c+f, a+d), max(b+c+d, a+e)}.

The row passes the **floor test** if

    A ≤ L    and    A ≤ c+d+e+f.                                    (1)

Each row satisfying (1) can have an arbitrary ranking, including ties.
In particular (1) holds if every triple covers every singleton, hence
if the maximum singleton value is at most three times the minimum.
It is strictly more general: in a ten-good row with six 4s and four 1s,
A=4, L≥4, the four smallest values sum to 4, but a triple of 1s falls
short. Identically zero rows require no special treatment.

**Theorem 1.** Four agents and ten goods satisfying (1) in every row
admit a complete EFX₀ allocation.

**Theorem 2.** For any n and 2n+2 goods satisfying (1) in every row,
it suffices that n−2 agents can each pick twice, one good per turn,
from the remaining goods in some prescribed sequence, each taking
a favorite remaining good on each turn, and all ending with pairs worth
at least their own A. Turns may interleave.

EFX₀ requires each agent to value her own bundle at least as highly as
each rival bundle after removal of *any* one good, including a zero.
Break ties consistently, using a fixed order per row throughout all
drafts. For Theorem 2 it suffices that some tie rules witness its premise.

## 1. Meaning of L

For a six-set S and triple T⊂S, write
F(S,T)=max(v(T), best pair value in S∖T). Then

    L = min F(S,T),

over all six-sets and triples therein. This follows because each ordered
six-set pointwise dominates the bottom six. For those bottom six,
if T contains a then v(T)≥a+e+f. If it also contains b or c then
v(T)≥a+c≥b+c; otherwise the complementary pair b,c is available.
Thus each such T gives F at least that for aef. When a is absent from T,
the second best label in S∖T is b,c,d or e. The cheapest corresponding
T is respectively def, bef, bcf or bcd. This is precisely the list in L.

Thus in any six-set every triple at least as valuable as the best
pair of its complement covers A by (1). Call such a triple *accepted*.
Furthermore, if a triple is rejected, its complement has a pair strictly
better than the rejected triple and worth at least A. Any four-set
covers A by the second inequality of (1).

## 2. The obstruction on six labels

Suppose two agents cannot split a six-set S into triples with each
accepting her own. Both must have exactly one acceptable side in every
split and agree on it: at least the more valuable side is always
accepted, so a flexible row or differing choices would succeed.

Within this section a≥b≥c≥d≥e≥f refer to the current six labels
in one observer's order, not necessarily the global bottom six.
Write e.g. aef for a triple. The following table is exhaustive.

| Class | Strict inequalities | Accepted triples | Incidence counts |
|---|---|---|---|
| D | a+e>b+c+d | containing a | 10,4,4,4,4,4 |
| M | b+c>a+d+e | containing at least two of a,b,c | 7,7,7,3,3,3 |
| H | b+c>a+e+f and a+d>b+c+e | containing a except aef; also bcd | 9,5,5,5,3,3 |

If bcd is rejected, this gives D. Otherwise aef is rejected. If
bce is rejected as well this gives H. Otherwise adf is rejected,
so b+c>a+d+f. Then bcf is accepted against ade, hence ade is
rejected and we have M.

In D all triples containing a beat all those without. In M all with
at least two of a,b,c beat all those with at most one. In H the cheapest
triple containing a apart from aef, namely adf, beats bce, the strongest
of their nine complements; bcd beats aef. The more valuable side is
always accepted and is unique here. Counting the accepted triples
containing each label gives the final column. As the two families
coincide, so do their class and each label group distinguished by the
counts. In M both observers agree on the top three (c>d+e). In H
they agree on a and on the bottom two (a>b+e and d>2e+f).

## 3. Deletion replay

Call a greedy sequence of distinct agents' two turns each *safe* if
every picker gets a pair worth at least her own A. A safe sequence of
n−2 pickers succeeds whenever the two remaining observers split the
residual six into accepted triples: both picked goods beat each remaining
good for their picker, while all recipients cover every singleton.

Assume a safe sequence of n−2 pickers exists and none succeeds. By
Section 2 both residual agents reject some triple. By Section 1 either
one can therefore be appended with two consecutive turns safely, because
her best residual pair covers A. Fix the other agent l. Among safe
sequences of these n−1 pickers, choose one minimizing **lexicographically
the four remaining values in l's row, sorted from smallest to largest**.
Call these remaining labels Q and give them to l. The choice is finite;
this step is not asserted to run in polynomial time.

For a picker p, omit both her turns and replay the rest. After any
turn the residual set contains the old residual: if C⊆D, the goods
in C not chosen by a greedy single pick cannot be chosen in D under
fixed tie breaking. Each surviving choice therefore weakly improves.
The replay is safe and leaves a six-set S⊇Q. All of S was available at
p's original first turn, since the preceding prefix is unchanged.
Her second pick also weakly dominates every good of Q.

No replay succeeds by assumption. Apply Section 2 on S to p and l.
Appending p for two consecutive turns to this replay would be safe
by Section 1. We show that p’s original pair covers every triple of Q,
using a,b,c,d,e,f now in p's order on S.

* In D, a>b+c. Any triple includes two labels other than a. The
  first pick covers those two, and the second covers the third.
* In M, Q contains at most one of a,b,c. Otherwise appending p would
  remove two such labels from S, leaving all three bottom labels
  plus a single top label. The bottom labels agree between p and l,
  and are strictly below every top label for l. The new sorted tuple
  contains every old bottom label and at least one more. At its first
  difference it is therefore strictly smaller, contrary to minimality.
  Each triple in Q thus contains two bottom labels, worth at most
  d+e<c. The first pick covers those two, the second the third.
* In H, Q must contain both bottom labels e,f. If not, appending p
  would remove a and one middle label, leaving both agreed bottom
  labels, strictly below all four others in l's order. The same
  strict lexicographic decrease is impossible. Each triple of Q
  contains a bottom label and one other label different from a.
  Their combined value is at most b+e<a; again the picks suffice.

The pairs cover every singleton by safety. The four-set Q covers all
singletons in l’s row by (1). This proves Theorem 2.

## 4. Four agents: obtaining a safe start

Fix each agent's favorite label under her tie rule.
If there are two different favorites, two corresponding agents take
one each, then a favorite remaining good each. This is safe and
Theorem 2 applies. If there is a common favorite x and some agent j
values her best pair outside x at least as much as x, have a different
agent i take x, followed by j’s two turns and i’s second. This too is
safe, so Theorem 2 applies.

Finally if all agents prefer x strictly to every pair outside it, give
x to one agent and split the rest arbitrarily into three triples.
Each residual triple covers its owner's A: take any three other goods
distinct from x and from the triple. Their best pair falls strictly
short of A, so the given triple covers A by Section 1. The owner of
x covers every trimmed triple, as do the triple owners. This proves
Theorem 1. ∎

## Additional corollaries and limits

For general n the premise of Theorem 2 is met if n−2 agents can be
matched to distinct goods each worth at least A−f in their own row.
Indeed let them pick once each in a first round so that they still
meet those cuts. Such an order exists: starting with the matching,
let a picker whose favorite available good is free or assigned to her
go first, freeing her old good if necessary. If every favorite is held
by another picker, rotate one directed cycle of favorite demands;
each member now holds a favorite, hence can go first. Repeat on the
remaining pickers. Then let everyone pick once more; the second pick
is worth at least f. The notation A,f here refers to each individual's
largest and smallest singleton. The matching condition is sufficient,
not necessary.

No argument here asserts that the premise of Theorem 2 is automatic
for general n, nor that (1) is necessary, nor that the unrestricted
additive EFX conjecture is resolved. For four agents, after obtaining
a safe two-picker draft,
one may try both assignments for every triple split of its residual
and, if none succeeds, append a third picker as in Section 3.
For these same three pickers, exactly 90 distinct words give two turns
to each. Test their safe words for the lexicographically minimal Q,
then test the three one-picker deletions for a successful triple split.
If none succeeds, the chosen Q completes the allocation by Section 3.

## Computational corroboration

Run `python3 verify_floor.py` with Python 3.10 or newer. The code needs
only the standard library. It checks the six-label classification on all
38,760 sorted rows with values in {0,...,14}; compares the five-term
formula against 1,681,680 explicit six-subsets of all 8,008 sorted
ten-vectors over {0,...,6}; checks the 16,777,216 labeled pairs over
{0,...,3} by grouping identical masks of acceptable triples; and
constructs and literally checks 16,013 allocations, including all
seven start/finish branches. These are finite corroborating tests
only, not an exhaustive proof over real valuations. The proof
above is independent of the code.

## Context

Amanatidis et al., [Theorem 4.4](https://arxiv.org/pdf/2001.09838),
prove an interval bound of 2 for arbitrary numbers of agents and
goods by modified round robin. Our result permits a larger interval
in the sizes and circumstances stated here; it does not supersede
their arbitrary-size theorem. Alkassar, Fouz and Mehlhorn give an
[unrestricted 4-agent result through nine goods](https://arxiv.org/abs/2608.08590).
Their Appendix A4 on rainbow matchings of three pair-demanders
concerns a different six-good problem. Our proof does not rely on that
paper's solver or on a computational existence theorem. No novelty or
priority claim is made.
