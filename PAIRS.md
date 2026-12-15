# Two unrestricted agents and a triple–pair test

**Theorem.** Fix $n\ge 2$. Let $M$ contain $3n-2$ indivisible goods. All agents have normalized monotone real valuations on subsets: $v_i(\varnothing)=0$ and $v_i(U)\le v_i(V)$ for $U\subseteq V$. Two agents $A,L$ are unrestricted beyond this. Each of the remaining $n-2$ agents (the regular agents) satisfies

$$
 v_i(B)\ge v_i(C)\quad\text{whenever}\quad
 |B|=3,\quad |C|=2,\quad B\cap C=\varnothing. \tag{1}
$$

Then there is a complete EFX₀ allocation. In fact, without querying $L$ one can prepare a menu of allocations protecting all the other agents, from which $L$ need only choose a favorite offered block. The block sizes are either $2,2,3,\ldots,3$ or $1,3,3,\ldots,3$.

Here EFX₀ means that for every ordered pair of distinct agents $i,j$ and **every** $g\in B_j$, one has $v_i(B_i)\ge v_i(B_j\setminus\{g\})$, including when a good has zero value. No strictness, additivity, common rankings or common types are assumed.

For four agents and ten goods only two rows are tested. In a nonnegative additive tested row the condition is exactly **sum of the three smallest singleton values ≥ sum of the two largest**: the extremal sets may be chosen disjointly, and all other comparisons follow. The two untested rows need not be additive. This is not an unrestricted four-agent theorem.

## Proof

Call a pair $Y$ **good** if some disjoint pair $R$ satisfies

$$
 v_A(R)\ \ge\ \max_{g\in Y}v_A(\{g\}).
$$

Otherwise call $Y$ bad. Two disjoint pairs cannot both be bad: using the other as a possible witness and then monotonicity would give $v_A(Y)>v_A(R)$ and $v_A(R)>v_A(Y)$. This uses strict inequalities only as consequences of *failure* of the weak test; ties cause no difficulty. A good pair exists since $|M|\ge 4$.

**First part of the menu.** For every good $Y$, offer $Y$ to $L$, give $A$ a favorite pair $R$ in $M\setminus Y$, and partition the remaining $3(n-2)$ goods arbitrarily into triples for the regular agents. The chosen $R$ works at least as well as the witness of goodness. Thus $A$ is EFX₀ toward $Y$ and toward every regular block: every deletion from the latter is a pair in $M\setminus Y$. Moreover every such deletion $X$ is itself good, witnessed by $R$, since $X\cap R=\varnothing$ and $v_A(R)\ge v_A(X)\ge v_A(\{g\})$ for all $g\in X$.

**Possible extra entry.** If an item $z$ belongs to no good pair, then every pair $X$ avoiding $z$ is good. Indeed, choose $h$ outside $X\cup\{z\}$, possible since $|M|\ge4$. The pair $\{z,h\}$ is bad and disjoint from $X$, so $X$ cannot be bad. In particular every item other than $z$ lies in a good pair, so there is at most one such $z$.

In this case offer $\{z\}$ to $L$, give $A$ a favorite triple in $M\setminus\{z\}$ and split the remaining $3(n-2)$ goods arbitrarily into triples for the regular agents. Agent $A$ is EFX₀ toward all regular blocks by maximality and monotonicity, and toward the offered singleton since its only deletion is the empty set. Every deletion from a known agent's triple is a good pair because it avoids $z$.

**Checking regular agents.** In every entry, a regular agent holds a triple. Every deletion from another block is a disjoint pair, singleton or the empty set. Condition (1) handles pairs; each singleton can be extended to a disjoint pair outside the agent's triple since for a regular agent to exist we have $n\ge3$ and $|M|\ge7$. Monotonicity handles the singleton, and normalization and monotonicity handle the empty set.

**Choosing an entry.** Every one-good deletion of a known agent's block is contained in an offered block: pair deletions of triples are themselves offered; singleton deletions of pairs lie in a good pair or equal the exceptional singleton. Give $L$ an entry maximizing $v_L$ on its offer. By monotonicity $L$ accepts that offer against every deletion. All other agents were checked independently of $L$, completing the proof. ∎

The menu has at most $\binom{|M|}{2}$ entries: if the extra singleton is needed, at least $|M|-1$ pairs are bad. It can be built using only singleton and pair queries to $A$, and additionally triple queries only in the exceptional case. Regular valuations need not be queried if (1) is promised. The allocation adapts to $L$; no single partition is asserted to work for all $L$.
