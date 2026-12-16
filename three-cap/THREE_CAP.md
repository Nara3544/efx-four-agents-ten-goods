# A common pair-dominating good for three rows is enough

## Theorem

Let four agents have nonnegative additive valuations on ten labelled goods. Let $G$ be a designated group of three of the agents, and write $D$ for the remaining agent. Suppose a good $x$ satisfies
$$
h_i:=v_i(x)\ \ge\ v_i(P)\qquad (i\in G,\ P\subseteq N:=M\setminus\{x\},\ |P|=2).
$$
Then there is a complete EFX₀ allocation in which $x$ is given alone to some member of $G$. The outsider $D$ is arbitrary within the stated additive domain. Neither $v_D(x)$ nor its rank matters.

Call members of $G$ capped. Every capped threshold $h_i$ covers the trims of all residual blocks of size at most three; this uses nonnegativity. We will reserve $x$ solely for capped agents.

For any nonempty block $W$, write $\rho_i(W)=\max_{g\in W}v_i(W\setminus\{g\})$. A row accepts its block if its value covers $\rho_i$ of every other block. The comparison includes deletion of zero-valued items. Singleton blocks have trim value zero.

### Two elementary two-agent facts

If each of two agents can separately partition a supply of at least two goods into two nonempty sides **both** reaching her own nonnegative target, there is a division into mutually EFX₀ nonempty blocks meeting both targets. The cutter chooses a bipartition into nonempty sides maximizing her minimum side value, breaking ties by maximizing the smallest cardinality among sides at the minimum value. She accepts either side: if a trim of a higher side beats the lower side, transferring the deleted good to the lower side strictly improves the minimum value or its tie break. The higher side in this argument has at least two goods, since a singleton has trim value zero. Thus the transfer keeps both sides nonempty. The chooser takes a favorite side, reaching at least half her total by additivity, hence her target.

Consequently two mutually EFX₀ nonempty blocks may be completed with any spare goods, preserving both owners' current utilities as lower bounds and restoring mutual EFX₀. First try appending all spares to one block, then the other. If neither works, each agent values the other old block plus all spares above her own old block, giving each her own cut at her old utility. Apply the preceding fact. This is the additive two-agent extension argument; compare [Alkassar et al., §3](https://arxiv.org/pdf/2611.37774#page=4).

## 1. Capped states

A state $(i,T)$ consists of a capped agent $i$ and $T\subseteq N$ with $v_i(T)>h_i$, with witnesses as follows:
1. A second capped agent $j$ covers every trim of $T$ with $x$: $h_j\ge\rho_j(T)$.
2. The last capped agent and $D$ have disjoint nonempty blocks in $N\setminus T$ that are mutually EFX₀, each covering the trims of $T$ in the owner's row.

Witnesses may leave goods unused; by two-agent extension they can always be completed while preserving their comparisons to $T$. No comparison by $i$ or $j$ against the two witnesses is required at this stage.

### Initialization

Split $N$ into nonempty EFX₀ blocks for two capped agents $A,B$ and the outsider $D$ by the three-agent additive theorem of [Chaudhury, Garg and Mehlhorn](https://arxiv.org/abs/2002.05119). For ties and zeroes one may perturb these three residual rows to strictly positive generic additive rows and pass to a constant-allocation subsequence. The blocks are nonempty before passage since an empty owner would reject a trim of a nonsingleton; the weak inequalities survive. Assign $x$ to the remaining capped agent $C$.

If $C$ objects to a trim of a capped owner's block, say $A$'s, choose an inclusion-minimal proper subset valued above threshold by at least one of $A,C$. The witnessing row can be $i$, the other $j$ by minimality. The other two owners $B,D$ cover the chosen set in full by EFX₀, and are mutual EFX₀ witnesses. This gives a state. The same argument applies to **any** residual EFX₀ allocation among two capped agents and $D$.

We are done unless $C$ objects to a trim of $D$'s block $Y$. Choose $T\subsetneq Y$ inclusion-minimal with $v_C(T)>h_C$. Give $T$ to $D$ and complete the two old capped blocks by two-agent extension, splitting $N\setminus T$ into $W_A,W_B$. Each capped owner still covers **all** of $T$, previously a proper subset of $Y$. If $D$ accepts, we have residual EFX₀; then $C$ accepts against $T$ by minimality and either we finish or the preceding paragraph gives a state.

Otherwise take a highest-valued single-deletion trim $U$ in $D$'s row of the two new blocks, say $U\subsetneq W_A$. It beats $T$ in $D$'s row and covers every trim of $W_B$. Thus $U$ for $D$ and $W_B$ for $B$ are mutual EFX₀ witnesses both covering $T$ in full: $B$ covers $U$ by mutual EFX₀ of $W_A,W_B$. Both blocks are nonempty. Choose a subset $T'\subseteq T$ inclusion-minimal among sets wanted above threshold by at least one of $A,C$. Such a set exists because $C$ wants $T$. As before, use the witnessing row as $i$ and the other as $j$. This gives $(i,T')$. In particular we never assume an outsider can be forced to leave her favorite block without receiving an acceptable replacement.

Fix this $i$. Among its states maximize $(v_i(T),|T|)$ lexicographically. This finite maximum handles ties and zeroes. In particular, no state for this same $i$ can replace $T$ by a strictly better set or by a strict superset: a strict superset cannot lower value by nonnegativity and increases the second coordinate if value ties.

## 2. Two blocks wanted by the fixed row

Take $j,B,C$ witnessing the maximum, completing the two blocks as above. If not done, either $i$ or $j$ objects to a trim of a witness block $Y$, since $j$ already accepts against $T$. Rename the owner of $Y$ as $B$ and the holder of the other block $Z$ as $C$. We have $|T|\ge3$ and $|Y|\ge4$ by pair dominance, while $Z$ is nonempty. Thus

$$
(|T|,|Y|,|Z|)\in\{(3,4,2),(3,5,1),(4,4,1)\}.
$$

We produce a proper subset $U\subset Y$ with $v_i(U)>v_i(T)$ and $F=N\setminus(T\cup U)$ of size two or three, or finish directly. In every branch $C$ with $Z$ covers every trim of $T$ **and** every proper subset of $Y$.

### 2a. $B$ is capped, $C=D$

**When $|T|=3$.** Among proper subsets of $Y$ choose an inclusion-minimal $U$ satisfying at least one of
$$
v_i(U)>v_i(T),\qquad v_j(U)>h_j,\qquad v_B(U)>h_B.
$$
One exists by the objection. Its size is three or four; all its trims are covered by $i$ at $v_i(T)$ and by $j,B$ at their thresholds. If $j$ or $B$ values $U$ above her threshold, give her $U$, the other $x$, $i$ its $T$, and $C$ all of $F$. The first three owners meet their thresholds and cover all trims of $T,F$ since these sets have at most three goods. They cover the required trims of $U$ by minimality. Agent $C$ keeps $Z$ and covers $U$ in full and the trims of $T$. Thus otherwise $v_i(U)>v_i(T)$.

**When $|T|=4$.** Now $|Y|=4$ and $|Z|=1$. Take $U$ to be an offending triple from $Y$, and let $k\in\{i,j\}$ be its objector. If $B$ values some triple $V\subset T$ above $h_B$, give $V$ to $B$, $U$ to $k$, $x$ to the other of $i,j$, and the remaining three goods to $C$. The three threshold holders cover all pairs; $C$ keeps $Z$ and covers both $U,V$ in full by her old comparisons. Otherwise $h_B\ge\rho_B(T)$. If $v_j(U)>h_j$, give $U$ to $j$, $x$ to $B$, $T$ to $i$, and $F$ to $C$. This works since $j,B$ cover the trims of $T$, $U,F$ have at most three goods, and $C$ keeps $Z$. Thus otherwise $i$ is the objector and $v_i(U)>v_i(T)$.

In the remaining branches, $i$ can hold either $T$ or $U$ against the other, since $v_i(U)>v_i(T)>h_i$ and $v_i(T)\ge\rho_i(U)$. Both capped rows $j,B$ cover trims of $T,U$ at their respective thresholds. Also $F$ strictly contains $Z$ and $C$ accepts $F$ against $T,U$.

Let either $j$ or $B$ choose a favorite of $T,U$. Give $i$ the other, $C$ the block $F$, and the remaining capped row $x$. Only the chooser could object, and only to a trim of $F$. If both choices fail, both $j,B$ strictly prefer a trim of $F$ to either $T,U$. Now $C$ can also be the chooser with $j$ getting $F$ and $B$ getting $x$, since $j$ covers both entire sets. Failure in all three trials forces
$$
\rho_k(F)>\max\{v_k(T),v_k(U)\}\qquad(k\ne i). \tag{1}
$$

### 2b. $B=D$, $C$ is capped

Choose $U\subsetneq Y$ inclusion-minimal with $v_i(U)>v_i(T)$ or $v_j(U)>h_j$, possible by the objection. Then $|U|\in\{3,4\}$, $|F|\in\{2,3\}$, $v_i(T)\ge\rho_i(U)$, $h_j\ge\rho_j(U)$. Capped $C$ covers all trims of $T,U$ with her block $Z$ and therefore also with $F$ and with $x$ (since $|Z|\le 2$).

If $v_j(U)>h_j$, proceed as follows.

* Suppose $\rho_i(T)>h_i$. Then $|T|=4$, $|U|=3$; replace $T$ by a triple $V\subset T$ with $v_i(V)>h_i$ and $F$ by $F'=F\cup(T\setminus V)$. Now all three blocks $V,U,F'$ are triples. Let $D$ choose her favorite of these three blocks. The capped agents $i,j,C$ take $V,U,F'$ respectively except that the displaced owner takes $x$. The thresholds cover all pair trims and $C$ with $F'$ covers $U,V$ in full because she keeps $Z$.
* Otherwise $h_i\ge\rho_i(T)$. Let $D$ choose her favorite of $T,U,F$. When she takes $F$ or $U$, give $i$ the block $T$ and assign the remaining blocks to $j,C$ with $j$ taking $U$ if available and $C$ taking $F$ if available, the other taking $x$. This works by the stated trim comparisons. If $D$ takes $T$, give $C$ the block $F$ and split $U,x$ between $i,j$. Give $i$ the block $x$ if $h_i\ge\rho_i(U)$; otherwise give $i$ the block $U$ worth more than $h_i$ and $j$ the singleton $x$. In either case the thresholds cover the trims of $T,F$, and the holder of $x$ covers those of $U$.

Assume therefore $v_j(U)\le h_j$. As in Section 2a, $i$ can hold either of $T,U$ against the other, and both other capped rows cover all trims of $T,U$ at threshold. Let $D$ choose her favorite of $T,U$, giving the other to $i$, with $F$ to $C$ and $x$ to $j$. Failure forces $D$ to strictly prefer a trim of $F$ to both $T,U$. Thus we may give $D$ the block $F$, let either $j$ or $C$ choose a favorite of $T,U$, give the other set to $i$ and assign $x$ to the remaining capped row. Only the chooser can object, and only to a trim of $F$. If neither trial succeeds, (1) holds again.

## 3. Improving the state

In both branches we have
$$
v_i(U)>v_i(T)>h_i,\qquad
h_k\ge\max\{\rho_k(T),\rho_k(U)\}\quad(k\in G\setminus\{i\}),
$$
and (1) for all three other rows, including $D$. For $e\in F$ put $S=T\cup\{e\}$ and $Q=F\setminus\{e\}$, where $|Q|=1$ or $2$.

**Case I.** Some $k\ne i$ and some $e\in F$ satisfy
$$
v_k(Q)\ge\max\{\rho_k(S),\rho_k(U)\}. \tag{2}
$$
If (2) holds for the outsider, take $k=D$ and let $l,m$ be the two other capped agents. Otherwise take a capped witness $k$, $l=D$ and $m$ the remaining capped agent. In this last situation $D$ strictly prefers $S$ to $U$ for **every** $e$. Indeed with $e_D$ least valuable in $F$ to $D$, $Q_D=F\setminus\{e_D\}$ beats $U$ by (1). Failure of (2) for $D,e_D$ implies $\rho_D(T\cup\{e_D\})>v_D(Q_D)$, and additivity gives $v_D(S)\ge v_D(T\cup\{e_D\})>v_D(U)$ for every $e$.

If $k=D$, we may choose $l$ with $v_l(S)>h_l$ whenever at least one of the two capped agents other than $i$ has that property. Thus in this case either $v_l(S)>h_l\ge \rho_l(Q)$ or $h_m\ge \rho_m(S)$.

* Let $l$ choose a favorite $R$ of $S,U$. If $v_l(R)\ge\rho_l(Q)$, give $l$ the block $R$, $k$ the block $Q$, and $i$ the other block $P$ of $S,U$. The two rows $k,l$ cover the trims of each other and of $P$: $l$ covers $P$ in full by choice, $k$ covers trims of both $S,U$ by hypothesis.
* Otherwise $Q$ has two goods, because the trim of a singleton has value zero and cannot beat a favorite. Give $l$ a most valuable singleton $q\in Q$ worth $\rho_l(Q)>\max\{v_l(S),v_l(U)\}$. Give $k$ her favorite $R$ of $S,U$, and $i$ the other block $P$. Again $l,k$ cover the trims of each other and of $P$: $l$ covers both sets in full and $k$ faces a singleton and her less preferred set. One good of $Q$ is left aside, which the state permits.

If $h_m\ge\rho_m(P)$ we have a new state $(i,P)$. Otherwise $P=S$, because $h_m\ge\rho_m(U)$. The current holder of $U$ is **capped**. If $k=D$, then $v_m(S)>h_m$ forces $v_l(S)>h_l$ by our choice of $l$, ruling out the second bullet. So the holder is $l$. If $l=D$, she strictly prefers $S$ to $U$ as proved above; the first bullet would give $P=U$, and in the second bullet the holder of $U$ is $k$.

In this case **move $S$ to $m$, $U$ to $i$, and $x$ to the previous holder of $U$**, leaving the row holding $Q$ or $\{q\}$ unchanged. That unchanged row covers the trims of both $S,U$ by construction. Row $m$ has $v_m(S)\ge\rho_m(S)>h_m$, which covers both $\rho_m(U)$ and every trim of the block of size at most two. The new $x$ holder covers $\rho(U)$ in her own row. Thus $(i,U)$ is a state. In all outcomes, $P=U$ is strictly better in value, or $P=S$ is a strict superset of $T$, contradicting maximality.

**Case II.** No such $k,e$ exist. For each $k\ne i$, choose $e$ least valuable to that row in $F$. Its own cut of $T\cup F=N\setminus U$ into $S,Q$ then satisfies
$$
v_k(Q)=\rho_k(F)>v_k(U)\ge\rho_k(U).
$$
Since Case I fails, $\rho_k(S)>v_k(Q)$. Thus both sides of this cut exceed $v_k(U)$ in this row. Use $D$ and one of the capped rows other than $i$ for the two-agent cut argument, obtaining mutual EFX₀ blocks each covering the required $\rho_k(U)$. The remaining capped row holds $x$ and covers the trims of $U$. This is a state $(i,U)$, strictly better. The contradictions prove the theorem. ∎

## Scope

If all three capped rows satisfy **strict** pair dominance, any pair reaching its owner's best singleton in those rows must contain $x$. A matching of such disjoint pairs to distinct owners has size at most two, and exactly two iff the outsider has a qualifying pair outside $x$ (use that pair and another row's $x$ plus a spare label). Without strictness, the theorem applies regardless of the matching number. For matching number two the new condition beyond four capped agents is exactly that there is some label dominating all outside pairs in three rows but not in the fourth, and no label doing so in all four. For instance, three rows each valuing $x$ at 30 and their other nine goods at 1 through 9, with the fourth valuing $x$ at 1 and the others at 2 through 10, are included. Two rows each valuing $x$ at 30, two others each valuing $y$ at 30, with all other entries in each row at most 9 and strictly positive, give matching number two but are not covered. We do not infer nonexistence or solve unrestricted 4 × 10.

### Sharpness of the number of capped rows for forcing a singleton

Two capped agents no longer guarantee that $x$ can be given alone. Let $A,B$ assign value 5 to $x$ and 2 to each other label. Let $C,D$ assign 9 to $y$ and 1 to each other label, including $x$. All values are positive. If a member of $\{A,B\}$ takes $x$ alone, no other block can have four or more labels since a trim has value at least 6. So the three remaining blocks are triples. At least one of $C,D$ then misses $y$, receiving value 3 but seeing a trim of value at least 9. If one of $C,D$ takes $x$ alone, some other block has size at least three and thus a trim worth at least 2, again impossible. With the other labels $a,b,c,d,e,f,g,h$, a complete EFX₀ allocation nevertheless exists: $A=\{x,a\}$, $B=\{b,c,d\}$, $C=\{y\}$, $D=\{e,f,g,h\}$. Own values in order are $7,6,9,4$; maximum other trims are $6,6,3,2$. This is not an EFX counterexample; it only shows why the singleton conclusion is specific to the stronger hypothesis.
