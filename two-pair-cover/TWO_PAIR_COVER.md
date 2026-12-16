# A common pair cover and two rows per top suffice for EFX₀

Consider four nonnegative additive rows and ten goods. Let x and y be distinct goods and N the other eight. In group X={A,B}, each row has x as a favorite singleton, and in group Y={C,D}, each has y as a favorite singleton. Each row values her designated favorite at least as highly as every pair contained in N. No comparison to a pair consisting of the other group’s top and a residual label is assumed.

Normalize each row by its designated top value so that its top is worth 1. If that value was zero, the entire original row was zero by nonnegativity and pair dominance; replace it by a normalized row valuing only its designated top at 1 and all other goods at zero. Any EFX₀ solution for the new profile is a solution for the original profile. This substitution leaves all comparisons of residual subsets strictly above their own cap unchanged. Every singleton in the entire instance is worth at most 1 in every row. A **charge** is a subset of N valued above 1 by some row. A minimal charge is inclusion-minimal globally. It has at least three goods; every trim of it is at most 1 in all rows. Write ρᵢ(S)=max over g∈S of vᵢ(S−g).

We seek a complete allocation such that each row's value for her own block is at least the value she assigns to any single-deletion trim of any other block. This includes deletions of zero-valued goods.

## Finding disjoint minimal charges or finishing directly

For a monotone nonnegative function w with w(∅)=0 on N a self-EFX₀ cut means a bipartition U,V into nonempty sides with each side worth at least the w-value of every single-deletion trim of the other. Such a cut is obtained by maximizing the minimum w-value, then maximizing the smallest cardinality among sides attaining that minimum. If some trim beats the other side, that other side uniquely attains the minimum. Transferring the deleted good to it improves the minimum or its tie-break. The trimmed side stays nonempty since the trim strictly beats a nonnegative value and we use w(∅)=0 throughout.

Let w(H)=maxᵢ vᵢ(H) over the four normalized rows. Choose a self-EFX₀ cut U,V for w. If a trim on one side has w-value greater than 1, the opposite side exceeds 1 as well. Each contains a global minimal charge, disjoint from the other, and their total size is at most seven.

Otherwise, give one row of each group her own top alone, leaving the other row of each group to take U and V as follows. Each side is accepted against the other by a row attaining w on that side, since self-EFX₀ for w bounds every row's valuation of the other side's trims. Each row accepts at least one side, for instance her favorite. There are two rows from different groups accepting opposite sides. Indeed if not, every cross-group pair of rows must both accept only the same single side, which, since the cross-group graph is connected, contradicts acceptance of each side by at least one row. Assign the two sides to such a pair. The top holders cover all trims by hypothesis, and the residual holders compare to singleton top blocks only through their empty trims.

## Disjoint global minimal charges

If two disjoint global minimal charges are supported by an X and a Y row respectively, give the charges to those rows and their two partners their own tops, with the at most two spares from N going one per top. Every owner's value reaches 1. Every trim of the top blocks is a singleton or empty, hence covered by every row, and minimality covers the other trims.

Suppose next that an X row A supports a minimal charge S and the other X row B supports a disjoint minimal charge R. Write L=N−S−R. If |L|≤1, give y alone to D and let C choose a favorite of S,R,{x}∪L. Give A,B their designated S,R if available, the displaced agent receiving {x}∪L. All nonchoosers reach 1 and all trims are ≤1 in their own rows. We may therefore assume S,R are both triples and |L|=2.

### Two disjoint charged triples supported by distinct X rows

Among all disjoint triples S,R⊆N with v_A(S)>1 and v_B(R)>1 maximize v_A(S)+v_B(R). Call the spares p,q. All these triples are globally minimal by pair dominance. Assume the opposite-group disjoint minimal-charge case above never occurs.

If either Y row, say D, values x+p or x+q above 1, give her such a pair, C the singleton y with the other spare appended, and A,B the blocks S,R respectively. Every owner reaches 1, and every trim is a singleton or a residual pair. We may therefore assume that all Y rows cover both x+p and x+q at 1.

Consider first {x,p,q}, S, R, {y}. D keeps y, C chooses a favorite of the other three, A and B take their designated triples when available and otherwise the x-block. If A and B each cover the trims of {x,p,q} at the values of their respective designated triples, this works. In particular D covers all trims of the x-block by the preceding early exit and the pair bound on N.

Otherwise call a row weak if its own designated triple fails that test. Without loss B is weak, and choose names so v_B(q)≥v_B(p). Then
$$
v_B(x+q)>v_B(R)=ρ_B(R+p)
$$
where the equality follows from maximality: a better triple in R+p could replace R while leaving S unchanged.

If v_A(S)≥ρ_A(R+p), use the four blocks {y},{x,q},S,R+p. D keeps y and C chooses a favorite among the other three. D covers all trims, since any charge for D in a triple of R+p would be a global minimal charge disjoint from S supported by A. For the other rows:
* If C chooses {x,q}, A takes S and B takes R+p.
* If C chooses R+p, A takes S and B takes {x,q}.
* If C chooses S, A takes {x,q} if it covers ρ_A(R+p), leaving B the block R+p; otherwise A takes R+p, worth more than v_A(x+q)≥1, and B takes {x,q}.

The only potentially high trim is that of R+p, and each row not owning it covers it by the stated tests. Every remaining trim is a singleton or a residual pair, including the singleton x in the trim of {x,q}, which is at most 1 in every row.

Suppose the test fails: v_A(S)<ρ_A(R+p). If A is not weak, then every triple containing p in R+p is at most v_A(x+p)≤v_A(S) in A's row. Hence v_A(R)>v_A(S). Necessarily v_B(R)≥ρ_B(S+p): otherwise A can take R and B a maximizing triple inside S+p, contradicting maximality. Now use {y},{x,q},S+p,R, again giving D the singleton y and C her favorite of the remaining three. D accepts since any D-charged triple in S+p would be disjoint from the B-charged R. If C takes {x,q}, A takes S+p and B takes R. If C takes S+p, A takes R and B takes {x,q}. If C takes R, A takes S+p and B takes {x,q}. These assignments work because v_A(R)>v_A(S)=ρ_A(S+p) by maximality, and v_B(x+q)>v_B(R)≥ρ_B(S+p).

If both are weak and both orientations fail, let p_B and p_A respectively denote the less valuable spare in the two rows. We have v_A(S)<ρ_A(R+p_B) and v_B(R)<ρ_B(S+p_A). The two improving triples in those right-hand sides are disjoint when p_A≠p_B. If p_A=p_B, change the spare in one of the improving triples to the other spare whenever both use the same one; this cannot lower its value in the receiving row. Thus both strict improvements can be made simultaneously, impossible.

Every simultaneous improvement above increases both values strictly above their old values, already greater than 1, so the replacement remains eligible for the optimization. The labels C and D are interchangeable throughout. This completes the two-distinct-claimants case (also with groups reversed). ∎

## One claimant per disjoint pair

We may now assume that for **every** pair of disjoint global minimal charges, the set of their supporting rows is the same singleton for both charges. Otherwise two distinct supporting rows would give one of the solutions above. Fix any such pair. After exchanging the names of groups or rows if necessary, their unique supporting row is A.

In a bipartition of N, require each side to contain a global minimal charge supported by A (feasible from the fixed pair), and maximize the same two criteria for w=v_A. The cut is still self-EFX₀ for A: if a trim beats the other side, it is worth more than 1 in A's row. It contains some global minimal charge; pairing it with the A-supported global minimal charge on the opposite side forces this new charge also to be supported only by A. Thus the transfer proving self-EFX₀ is still admissible. Denote the resulting sides by S,T. Both reach more than 1 for A. Their sizes are 3 and 5, or 4 and 4. **Every triple contained on either side is worth at most 1 for every row other than A.** Indeed otherwise it is a global minimal charge supported by that other row, disjoint from an A-supported charge on the opposite side.

For each of the two Y rows k put
$$
d_k=\max\{\rho_k(S),\rho_k(T)\}.
$$

* If each Y row has d_k≤v_k(x), give x alone to D and y alone to C. Let B take a favorite of S,T and give A the other side. Both top holders cover all trims since v_C(y)≥v_C(x), and both residual owners accept by choice and self-EFX₀.
* Otherwise designate a Y row with d_k>v_k(x) as D, giving priority to one with d_k>1 if any exists. Let W be a side with a trim Q=W−p attaining d_D, and V the opposite side. Give D the block Q, C the singleton y, B the block {x,p}, and A the block V. D covers all trims: D values Q above x, covers p since each singleton in W is contained in a trim of W, and covers every trim of V by maximization. A covers the trims of Q by self-EFX₀, and covers the singleton trims of {x,p} since v_A(V)>1.

If |V|≤4, also |Q|≤4. All trims of these two blocks are worth at most 1 to B and C by the triple observation and pair dominance. Thus the assignment is complete EFX₀ in this case.

If |V|=5 then |W|=3 and |Q|=2. Therefore d_D=v_D(Q)≤1 and by the priority rule d_C≤1 too. Thus C covers all trims. If B accepts, we are done. Otherwise ρ_B(V)>v_B(x+p)≥1, since all other trims involve just one good or none. Interchange the blocks of A and B. Now B has V worth above 1 and covers all singleton trims. And
$$
v_A(x+p)\;\ge\;v_A(Q+p)=v_A(W)\;\ge\;\rho_A(V)
$$
by pair dominance of x over Q and self-EFX₀ of W,V in A's row. Thus A also accepts. The other two rows face exactly the same blocks as before. This finishes the sole-claimant case, and the theorem. ∎

## Scope

The result is for nonnegative additive valuations on ten labelled goods with a two-label set meeting every pair worth more than a designated top in its row, and two designated top rows per label. This includes all profiles with two pair-dominant labels assigned to two rows each. In fact it applies whenever the colored matching number of disjoint pairs weakly covering a row’s maximum singleton is exactly two and there are two distinct top labels admitting a 2+2 assignment: if any pair in N reached a row’s top, disjoint pairs built from one remaining row of each group using x or y and distinct fresh spares would furnish a third pair, impossible. The result does not prove the unrestricted four-agent case.
