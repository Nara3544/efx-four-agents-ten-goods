# Complete EFX₀ with a common pair-dominating good

This hand proof covers a restricted class, not general four-agent existence. It has been independently checked.

## Statement

Let four agents have nonnegative additive real valuations on ten labelled goods. If a good $x$ satisfies

$$
h_i:=v_i(x)\ge v_i(P)\quad\text{for every agent }i\text{ and every pair }P\subseteq N:=M\setminus\{x\},
$$

there is a complete EFX₀ allocation in which $x$ is given alone. The recipient of $x$ is not prescribed.

For any nonempty block $W$, write $\rho_i(W)=\max_{g\in W}v_i(W\setminus\{g\})$. A row accepts its block if its value covers $\rho_i$ of every other block. The comparison includes deletion of zero-valued items. Singleton blocks have trim value zero.

### Two elementary two-agent facts

If each of two agents can separately partition a supply of at least two goods into two nonempty sides **both** reaching her own nonnegative target, there is a division into mutually EFX₀ nonempty blocks meeting both targets. The cutter chooses a bipartition maximizing her minimum side value, breaking ties by maximizing the smallest cardinality among sides at the minimum value. She accepts either side: if a trim of a higher side beats the lower side, transferring the deleted good to the lower side strictly improves the minimum value or its tie break. The higher side in this argument has at least two goods; if the minimum side was empty the same transfer is allowed when optimizing over all partitions. Nonempty choice follows by the tie break, or one can optimize only over nonempty sides. The chooser takes a favorite side, reaching at least half her total by additivity, hence her target.

Consequently two mutually EFX₀ nonempty blocks may be completed with any spare goods, preserving both owners' current utilities as lower bounds and restoring mutual EFX₀. First try appending all spares to one block, then the other. If neither works, each agent values the other old block plus all spares above her own old block, giving each her own cut at her old utility. Apply the preceding fact. This is the additive two-agent extension argument; compare [Alkassar et al., §3](https://arxiv.org/pdf/2611.37774#page=4).

## 1. The state and its maximum

Call $(i,T)$ a state if $T\subseteq N$, $v_i(T)>h_i$, and the other three agents can be named $j,B,C$ so that:

1. $j$ can hold $x$ against $T$: $h_j\ge\rho_j(T)$.
2. $B,C$ have disjoint nonempty blocks within $N\setminus T$ that are mutually EFX₀, with each block covering $\rho_k(T)$ in its owner's row $k=B,C$.

There is no requirement that $i$ or $j$ accept the two witness blocks, and the witnesses need not exhaust $N\setminus T$. Completing the two witness blocks by the extension argument preserves their comparisons against $T$; $x$ alone poses no comparison. The identities $j,B,C$ may change between states.

A state exists unless we already have a complete solution. To see this, use [Chaudhury, Garg and Mehlhorn](https://arxiv.org/abs/2002.05119) to split the nine goods of $N$ completely among any three agents in EFX₀ fashion with nonempty blocks. If needed perturb the residual valuations to strictly positive generic additive ones and pass to a constant-allocation subsequence. Before passage no block can be empty, since an empty holder would reject a trim of a nonsingleton. All weak inequalities persist in the limit.

Give $x$ alone to the omitted agent $D$. If this fails, she values a proper subset of some other block $X$ above $h_D$. Let $A$ own $X$. Choose a proper subset $T$ of $X$ inclusion-minimal among those valued above $h_k$ by **at least one** of $k=A,D$. Let $i$ be a witnessing row and $j$ the other of $A,D$. Minimality implies $h_j\ge \rho_j(T)$. The other two rows already cover all of $T$, a proper subset of $X$, by the original EFX₀ comparisons. These are witnesses to a state.

Fix this $i$. Among its states maximize $(v_i(T),|T|)$ lexicographically. Nonnegativity and the second lexicographic coordinate handle equal-value supersets, including zero-valued goods. In particular, no state for this same $i$ can replace $T$ by a strict superset or a strictly better set.

## 2. Two blocks wanted by the fixed row

Take $j,B,C$ witnessing the maximum, completing the two blocks as above. If not done, either $i$ or $j$ objects to a trim of a witness block $Y$, since $j$ already accepts against $T$. Rename the owner of $Y$ as $B$ and the holder of the other block $Z$ as $C$. We have $|T|\ge3$ and $|Y|\ge4$ by pair dominance, while $Z$ is nonempty. Thus

$$
(|T|,|Y|,|Z|)\in\{(3,4,2),(3,5,1),(4,4,1)\}.
$$

We produce a proper subset $U\subset Y$ with $v_i(U)>v_i(T)$ and $F=N\setminus(T\cup U)$ of size two or three, or finish directly. In every branch $C$ with $Z$ covers every trim of $T$ **and** every proper subset of $Y$.

**When $|T|=3$.** Among proper subsets of $Y$ choose an inclusion-minimal $U$ satisfying at least one of
$$
v_i(U)>v_i(T),\qquad v_j(U)>h_j,\qquad v_B(U)>h_B.
$$
One exists by the objection. Its size is three or four; all its trims are covered by $i$ at $v_i(T)$ and by $j,B$ at their thresholds. If $j$ or $B$ values $U$ above her threshold, give her $U$, the other $x$, $i$ its $T$, and $C$ all of $F$. The first three owners meet their thresholds and cover all trims of $T,F$ since these sets have at most three goods. They cover the required trims of $U$ by minimality. Agent $C$ keeps $Z$ and covers $U$ in full and the trims of $T$. Thus otherwise $v_i(U)>v_i(T)$.

**When $|T|=4$.** Now $|Y|=4$ and $|Z|=1$. Take $U$ to be an offending triple from $Y$, and let $k\in\{i,j\}$ be its objector. If $B$ values some triple $V\subset T$ above $h_B$, give $V$ to $B$, $U$ to $k$, $x$ to the other of $i,j$, and the remaining three goods to $C$. The three threshold holders cover all pairs; $C$ keeps $Z$ and covers both $U,V$ in full by her old comparisons. Otherwise $h_B\ge\rho_B(T)$. If $v_j(U)>h_j$, give $U$ to $j$, $x$ to $B$, $T$ to $i$, and $F$ to $C$. This works since $j,B$ cover the trims of $T$, $U,F$ have at most three goods, and $C$ keeps $Z$. Thus otherwise $i$ is the objector and $v_i(U)>v_i(T)$.

In both remaining branches the following hold:

* $i$ can hold either $T$ or $U$ against the other: $v_i(U)>v_i(T)>h_i$ and $v_i(T)\ge\rho_i(U)$.
* Each of $j,B,C$ covers all trims of $T,U$ at her threshold. For $j,B$ this follows from the tests above; for $C$, $v_C(Z)\ge\max\{\rho_C(T),v_C(U)\}$ and $|Z|\le2$, so $h_C\ge v_C(Z)$.
* $F$ strictly contains $Z$ and $|F|\in\{2,3\}$. Agent $C$ accepts $F$ against $T,U$.

First let either $j$ or $B$ choose a favorite of $T,U$. Give $i$ the other, $C$ the block $F$, and the remaining row $x$. Only the chooser could object, and only to a trim of $F$. If both choices fail, **both** $j,B$ strictly prefer a trim of $F$ to either $T,U$ in their respective rows. Now $C$ can also be the chooser, with $j$ getting $F$ and $B$ getting $x$: $j$ covers even the two entire sets. Failure in all three trials forces
$$
\rho_k(F)>\max\{v_k(T),v_k(U)\}\qquad(k\ne i). \tag{1}
$$

## 3. The improving move

We show that (1) contradicts the maximal state. For any $e\in F$, put $S=T\cup\{e\}$ and $Q=F\setminus\{e\}$. Thus $|Q|=1$ or $2$.

**Case I.** Some $k\ne i$ and some $e\in F$ satisfy
$$
v_k(Q)\ge\max\{\rho_k(S),\rho_k(U)\}.
$$
Name the other two rows besides $i,k$ as $l,m$. We build two disjoint mutually EFX₀ witnesses for a new state, with provisional $x$ holder $m$.

* Let $l$ choose a favorite $R$ of $S,U$. If $v_l(R)\ge\rho_l(Q)$, give $l$ the block $R$, $k$ the block $Q$, and $i$ the other block $P$ of $S,U$. The two rows $k,l$ cover the trims of each other and of $P$: $l$ covers $P$ in full by choice, $k$ covers trims of both $S,U$ by hypothesis.
* Otherwise $Q$ has two goods. Give $l$ a singleton $q\in Q$ worth $\rho_l(Q)>\max\{v_l(S),v_l(U)\}$. Give $k$ her favorite $R$ of $S,U$, and $i$ the other block $P$. Again $l,k$ cover the trims of each other and of $P$: $l$ covers both sets in full and $k$ faces a singleton and her less preferred set. One good of $Q$ is left aside, which the state permits.

If $h_m\ge\rho_m(P)$ we have a new state $(i,P)$. Otherwise $P=S$, because $h_m\ge\rho_m(U)$. In this case **move $S$ to $m$, $U$ to $i$, and $x$ to the previous holder of $U$**, leaving the row holding $Q$ or $\{q\}$ unchanged. That unchanged row covers the trims of both $S,U$ by construction. Row $m$ has $v_m(S)\ge\rho_m(S)>h_m$, which covers both $\rho_m(U)$ and every trim of the block of size at most two. The new $x$ holder covers $\rho(U)$ in her own row. Thus $(i,U)$ is a state. In all outcomes, $P=U$ is strictly better in value, or $P=S$ is a strict superset of $T$, contradicting maximality.

**Case II.** No such $k,e$ exist. For each $k\ne i$, choose $e$ least valuable to that row in $F$. Its own cut of $T\cup F=N\setminus U$ into $S,Q$ then satisfies
$$
v_k(Q)=\rho_k(F)>v_k(U)\ge\rho_k(U).
$$
Since Case I fails, $\rho_k(S)>v_k(Q)$. Thus both sides of this cut exceed $v_k(U)$ in this row. Use any two rows other than $i$ and the two-agent cut argument to obtain mutually EFX₀ blocks each covering its own $\rho_k(U)$. The remaining row holds $x$ and covers $\rho(U)$ by Section 2. This is a state $(i,U)$, again strictly better.

The contradictions finish the proof. ∎

### Consequence

If no two distinct agents can receive disjoint pairs each reaching that row's largest singleton, they all share the same unique favorite $x$ (two distinct favorite labels could be padded separately). Each pair outside $x$ then lies strictly below its row's value of $x$ (otherwise add the $x$ star of another agent). This regime therefore satisfies the hypothesis, though the theorem allows equality too. Nothing here implies existence for the unrestricted four-agent ten-good problem without such a common good.