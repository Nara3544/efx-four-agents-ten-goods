# Eliminating a two-plus-one favorite collision

Use the setting of [the single-regular-row reductions](REGULAR_PARTIAL.md): 4 nonnegative additive rows, 10 goods, and one row R in which every triple covers every pair. Write $H_i$ for the highest singleton value of a non-R row $i$. Throughout, choosing an arbitrary favorite includes choosing any one of tied maxima. All protections are comparisons against every one-good deletion, including deletions of zero-valued goods.

**Proposition.** If the three non-R agents do not all have the same **unique** favorite good, there is a complete EFX₀ allocation.

Choose favorites not all the same. If they are all different, append a different unused good to each, then use the disjoint safe pairs test in REGULAR_PARTIAL. Otherwise A and B favor $x$, C favors $y\ne x$. Put $V=M\setminus\{x,y\}$ (eight goods). Write $K_i(S)$ for the largest value of a triple from $S$ in row $i$, and $L_i$ for the largest value of a pair from $V$. Write $v_i(g)$ for a singleton value.

Assume there are no three disjoint safe pairs, since otherwise we are done. Then
$$
  H_A>L_A,\qquad H_B>L_B:
$$
otherwise give a safe pair from $V$ to one of them and extend $x$ for the other and $y$ for C by different unused goods.

If $H_C\ge K_C(V)$ and e.g. $H_A\ge K_A(V)$, give C and A the singletons $y,x$ and apply test 3. The same works with B. In the remaining case with $H_C\ge K_C(V)$, A takes a favorite triple in $V$, B and C take $x,y$ each with one filler, and R takes the remaining triple. Everyone covers all singleton trims and all pair trims in $V$. Hence assume
$$
 K_C(V)>H_C.
$$

For $i=A,B$ call $g\in V$ an extension for $i$ when $v_i(y)+v_i(g)\ge H_i$. If neither has an extension, both value $x$ at least as much as every pair outside it, so test 2 applies. Otherwise choose a row D having an extension, call the other row E, and choose D's favorite item $d$ of $V$, automatically an extension.

If **any** extension $g$ for either row $i$ has $K_C(V\setminus\{g\})\ge H_C$, give $i$ the pair $\{y,g\}$, the other row $x$ with a filler, C a favorite triple from $V\setminus\{g\}$ (choose the filler outside this triple), and R the residual triple. All singleton trims are covered; the only pair trims lie in $V$, and C has a best triple in the available set.

Thus, for every extension $g$,
$$
 H_C>K_C(V\setminus\{g\}).
$$
In particular all extensions lie in a favorite triple $W$ for C on $V$. Choose $c$ as C's favorite label in $V\setminus\{d\}$ and choose $W$ containing $c,d$, possible because every best triple contains $d$. Set $F=V\setminus W$, of size five. A pair consisting of $y$ and an element of $F$ is worth less than $H_E$ to E.

If $K_E(V\setminus\{d\})\ge H_E$, give C the singleton $y$, D the pair $\{x,d\}$, E a favorite triple in $V\setminus\{d\}$, and R the four remaining goods. C accepts by the last display. D covers any triple in $V\setminus\{d\}$ since $x$ covers any pair in $V$ and $d$ covers every item of $V$ in D's row. E covers every singleton and R's trims by choice. R covers all trims by regularity. Thus henceforth
$$
 H_E>K_E(V\setminus\{d\}).
$$

**All remaining trials give E the singleton $x$.** E covers all pair trims in $V$, every pair consisting of $y$ and an item of $F$, and all triples in $V$ avoiding $d$. In every trial R receives a largest block of size three or four against other blocks of size at most three, so R accepts.

1. Give C the pair $\{y,c\}$, D a favorite triple of $V\setminus\{c\}$ containing $d$, and R the other four goods. C covers every pair of $V$ (at most one item can be $d$, and $c$ is best outside $d$), and R's trims avoid $d$. D covers R's trims by choice and $c$ via $d$. Thus failure means
$$
 v_D(y)>K_D(V\setminus\{c\}).
$$
Assume this strict inequality in what follows.

2. Let $u,v$ be C's two best items in $F$. If $H_C+v_C(u)+v_C(v)<L_C$, then C's best pair in $V$ must contain $d$ since $K_C(V\setminus\{d\})<H_C$. Give C that pair $\{d,c\}$, D the triple $\{y,u,v\}$, and R the residual four goods. C covers every trim of D by the branch inequality and every trim of R since $d$ is absent. D covers the pair's singleton trims (even $c$ is worth at most $d$ to D) and R's trims because they avoid $c$.

3. Otherwise, $\{y,u,v\}$ covers all pairs of $V$ for C. Let $t$ be D's favorite item in $F$. First give D $\{y,t\}$, C the triple $W$, and R the residual four-set. C covers all singleton trims and R's trims by choice, and D covers R's trims because they avoid $c$. If this fails, some pair $U\subset W$ satisfies
$$
 v_D(U)>v_D(y)+v_D(t).
$$
Now give C $\{y,u,v\}$ and D a favorite triple of $V\setminus\{u,v\}$, leaving R the last triple. D's triple covers $U$ by choice; hence it covers $y$ with either $u$ or $v$. It also covers the pair $\{u,v\}$ and R's pair trims (for the former, $y$ need not be a global favorite, but $v_D(y)>K_D(V\setminus\{c\})$ covers $\{u,v\}$). C covers all pair trims by the branch condition. E covers $\{y,u\}$ and $\{y,v\}$ because $u,v\in F$, and all remaining pairs lie in $V$. This finishes the proof. ∎

The case of three identical unique favorites is handled separately in [the common-favorite proposition](COMMON.md). The proposition does not assert unrestricted 4-by-10 EFX₀.
