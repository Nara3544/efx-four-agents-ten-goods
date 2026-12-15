# Eliminating a common favorite with one regular row

Work in the setting of [the single-regular-row reductions](REGULAR_PARTIAL.md): four nonnegative additive agents, ten goods $M$, and one row R in which every triple covers every pair. Write $v_i(g)$ for the value of a singleton. All acceptability comparisons are against every one-good deletion (trim), including deletions of zero-valued goods.

**Proposition.** If the three non-R agents share a favorite $x$, there is a complete EFX₀ allocation.

Put $N=M\setminus\{x\}$. For each non-R agent $i$, write $H_i=v_i(x)$, $y_i$ for a favorite good in $N$, $Y_i=v_i(y_i)$, and $P_i$ for a top pair of $N$ containing $y_i$. Define $K_i(S)$ as the largest value to $i$ of a triple in $S$. Call a pair safe for $i$ if its value is at least $H_i$, and call $i$ strong if $v_i(P_i)>H_i$. Fix consistent tie breaks when needed.

The disjoint safe pairs test and two-singleton-recipient test in REGULAR_PARTIAL already solve the case of three disjoint safe pairs or two non-strong rows, respectively. Assume neither applies. Thus **at least two rows are strong**, and **no two distinct rows have disjoint safe pairs in $N$**: otherwise give $x$ with an unused filler to the third row and apply the disjoint safe pairs test.

## Forced residual bounds

We may assume that for every strong A and every non-R agent $i$,
$$
 Y_i>K_i(N\setminus P_A). \tag{1}
$$
Here is the reduction. Fix strong A, and denote the other agents besides R by B,C, in either order.

* If $K_B(N\setminus P_A)\ge H_B$, give A $P_A$, B a favorite triple in $N\setminus P_A$, C the pair consisting of $x$ and one unused good, and R the last triple. All singleton trims are covered by safety. A covers all pair trims as they lie in $N$. B covers R's trims by choice. Every pair outside $P_A$ in $N$ is worth less than $H_C$ to C because disjoint safe pairs are impossible. Thus C accepts too.
* Hence we may suppose $H_B>K_B(N\setminus P_A)$ and likewise for C, for every strong A. The same bound holds for A itself: choosing another strong row D, $H_A>K_A(N\setminus P_D)\ge K_A(N\setminus P_A)$ because removing A's own top two goods minimizes its best remaining triple.
* Now give A $P_A$, B a favorite triple of $N\setminus P_A$, C $x$ alone, and R the remaining four goods. A and C cover every trim within $N\setminus P_A$ by the established bounds and monotonicity; C covers the singleton trims of $P_A$. R accepts as every rival trim has size at most two. B covers R's trims by choice, so failure forces $Y_B>K_B(N\setminus P_A)$. Applying this for all ordered choices of A,B gives (1) when $i\ne A$; for $i=A$ use another strong row D and the same top-two removal inequality.

Consequently every $P_A$ of a strong A contains **all** the chosen favorites $y_i$: otherwise a triple outside $P_A$ containing one would refute (1). Since there is a strong row and each such pair has size two, three distinct residual favorites are impossible.

## Two different residual favorites

Suppose A,B favor $y$ in $N$ and C favors $z\ne y$. Every strong top pair is $\{y,z\}$. Set $F=N\setminus\{y,z\}$, of size seven. Give A the singleton $x$, B the pair $\{y,d\}$ where $d$ is B's favorite item of $F$, C the triple $\{z,e,f\}$, and R the other four goods. Choose distinct $e,f\in F\setminus\{d\}$ satisfying
$$
 v_A(z)+v_A(g)\le H_A\qquad(g=e,f).
$$
If possible this works: all three rows cover every triple or smaller set in $F$ by (1); A covers the remaining trims by choice and maximality of $x$; B covers $z$ with either filler by the choices of $y,d$; and C covers the pair's singleton trims by holding $z$. R covers all rival trims.

If no such choice exists, at least five elements $g$ of $F$ satisfy $v_A(z)+v_A(g)>H_A$. Exchange A and B and try again. A second failure gives at least five $h\in F$ with $v_B(z)+v_B(h)>H_B$. Choose $g\ne h$. Then $\{y,g\}$ is safe for A since $v_A(y)\ge v_A(z)$, while $\{z,h\}$ is safe for B, contrary to disjointness being impossible.

## A single residual favorite

Write $y=y_i$ for all three agents and $V=N\setminus\{y\}$, of size eight. Write $P_A=\{y,z_A\}$ for each strong A, so (1) reads $Y_i>K_i(V\setminus\{z_A\})$ for every $i$.

If $Y_i\ge K_i(V)$ for every $i$, give $y,x$ as distinct singletons and apply test 3 of REGULAR_PARTIAL. Otherwise choose B with $K_B(V)>Y_B$ and let $T$ be B's favorite triple of $V$. By (1), $T$ contains $z_A$ for **every** strong A. Put $F=V\setminus T$ (five goods), and call the two other non-R agents C,D.

For $i=C,D$, let $U_i$ consist of the two best goods in $V$, chosen to include $z_i$ whenever $i$ is strong. Let $d_i$ be $i$'s favorite item in $F$. Call $i$ dangerous if $v_i(U_i)>H_i$. A dangerous row is strong because $P_i$ is a best pair in $N$. Choose the names C and D so that C is dangerous if either is, and otherwise C is strong; this is possible since at least two of the three rows are strong. In particular $z_C\in U_C\cap T$.

**First trial.** Give B $T$, C the pair $\{y,d_C\}$, D the singleton $x$, and R the remaining four goods. This trial succeeds if
$$
 v_C(U_C)\le Y_C+v_C(d_C),\qquad v_D(U_D)\le H_D. \tag{2}
$$
Indeed these cover the pair trims of $T$. C and D cover the trims of R by (1) since R's block avoids $y,z_C$, and D covers the pair's singleton trims by holding $x$. B covers the pair's singleton trims by $v_B(T)>Y_B$ and R's trims by maximality on $V$. R accepts by regularity. Try also giving D the pair $\{y,d_D\}$ and C the singleton $x$, using (2) with C,D interchanged. B still gets the same $T$ containing the original $z_C$, so both rows still cover R's trims by (1) with the original strong index C, even if D is not strong. Suppose both sufficient tests fail.

**Exchange.** There are distinct $e,f\in F\setminus(U_C\cup U_D)$: $F$ has five goods, and $U_C$ has at most one in $F$ because $z_C\in T$. Each $g=e,f$ satisfies
$$
 Y_C+v_C(g)\le v_C(U_C),\qquad
 Y_D+v_D(g)\le H_D. \tag{3}
$$

* For the first inequality, if D is not dangerous then failure of (2) implies $v_C(U_C)>Y_C+v_C(d_C)$, as needed. If D is dangerous, C is dangerous too, and $\{y,g\}$ is disjoint from the safe pair $U_D$, so $Y_C+v_C(g)<H_C<v_C(U_C)$.
* For the second inequality, if C is dangerous then $\{y,g\}$ is disjoint from the safe pair $U_C$, giving $Y_D+v_D(g)<H_D$. If C is not dangerous, neither is D, and failure of the interchanged test implies $H_D\ge v_D(U_D)>Y_D+v_D(d_D)$.

Give C $U_C$, D the singleton $x$, B the triple $\{y,e,f\}$, and R the remaining four goods. R's block lies in $V\setminus\{z_C\}$, so every non-R row covers its trims by (1) and the fact that each now holds value at least $Y_i$ (for C this follows from (3) and nonnegativity). B and D cover the singleton trims of C's pair by holding $y,x$ respectively. C and D cover every trim of B's triple by (3), since $y$ is a residual favorite in both rows. R accepts as before. ∎

Together with [the distinct-favorites proposition](DISTINCT.md), this gives complete EFX₀ for **one** regular additive row and three otherwise unrestricted nonnegative additive rows at four agents and ten goods. It does not resolve the case with no regular row.
