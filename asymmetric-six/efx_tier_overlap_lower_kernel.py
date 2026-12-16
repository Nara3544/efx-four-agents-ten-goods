#!/usr/bin/env python3
"""Independent rational-and-propositional kernel for the 9/6/2 lower-cone overlaps-2-and-3 secretive-closure UNSAT trace.
No calls to Z3 or external packages. Reads a JSON proof from stdin.
Usage: python3 efx_tier_overlap_lower_kernel.py < proof.json
Adapted from the rational Hall3 kernel; regenerates the different closure input.
"""
from fractions import Fraction as F
from functools import cache
from itertools import product
import collections, json, sys

overlap=int(sys.argv[1]) if len(sys.argv)>1 else 3
if overlap not in (2,3):raise ValueError('overlap must be 2 or 3')
DIM=10+{2:81,3:72}[overlap]
ZERO=(F(0),)*(DIM+1)
BOT=('false',)
TOP=('true',)
PROOF_KINDS={'asserted','hypothesis','th-lemma','unit-resolution','lemma','rewrite','trans','monotonicity','mp','not-or-elim','def-axiom'}

def need(b,why='invalid proof'):
    if not b:
        raise ValueError(why)
def base():
    from itertools import combinations, permutations
    # Independent enumeration: choose quartet of masks and make each good owner
    # one of the four from a word in 4^10. Restrict least-block representatives.
    # Check known-row deletion inequalities directly after the row 3 choice.
    red=[9]+[6]*4+[2]*5
    right={g for g in range(1,10) if g<=overlap or 5<=g<=8-overlap}
    blue=[9]+[6 if g in right else 2 for g in range(1,10)]
    known_corners=[tuple(([h]+[m if g in T else 1 for g in range(1,10)])for h,m in ((3,2),(4,3),(5,3)))for T in (set(range(1,5)),right)]
    # Direct literal deletion tests, memoized once per partition and row.
    plans=[]
    for seq in product(range(4), repeat=10):
        if seq[0]!=0 or len(set(seq))!=4:continue
        B=tuple(tuple(g for g in range(10) if seq[g]==j) for j in range(4))
        if not (B[0]<B[1]<B[2]<B[3]):continue
        good=[]
        for row in (red,blue):
            scores=tuple(sum(row[h] for h in D) for D in B)
            good.append({i for i in range(4) if all(scores[i]>=scores[j]-row[g]
                         for j in range(4) if j!=i for g in B[j])})
        for i in range(2):
            for v in known_corners[i]:
                good[i]={j for j in good[i] if sum(v[h] for h in B[j])>=max(sum(v[h]for h in Q)-min(v[h]for h in Q)for Q in B)}
        for i in range(4):
            if all(j==i or any(a in good[0] and b in good[1] for a,b in permutations(
                         tuple(k for k in range(4) if k!=i and k!=j))) for j in range(4)):
                for j in range(4):
                    if j==i:continue
                    C=[a for a in range(4)if a!=i and a!=j]
                    p=next((a,b)for a,b in permutations(C)if a in good[0] and b in good[1])
                    for a in (0,1):
                        for corner in known_corners[a]:
                            S=[sum(corner[g]for g in Q)for Q in B]
                            need(S[p[a]]>=max(S[b]-min(corner[g]for g in B[b])for b in range(4)),
                                 'template prepared matching is not corner-robust')
                plans.append((i,B))
    need(len(plans)=={2:3684,3:3776}[overlap])
    TR=sorted(set(tuple(g for g in B[j] if g!=h) for j,B in plans for h in B[j]))
    need(len(TR)==DIM-10)
    ti={T:i+10 for i,T in enumerate(TR)}
    def atom(terms,c=0,strict=False):
        row=list(ZERO)
        for k,n in terms:row[k]+=n
        row[-1]=F(c)
        return ('q',strict,tuple(row))
    axioms={atom([(g,1)],c=-1) for g in range(10)}
    types=[(red[i],blue[i]) for i in range(10)]
    axioms|={atom([(i,1),(i+1,-1)]) for i in range(1,9) if types[i]==types[i+1]}
    if overlap==0:axioms.add(atom([(1,1),(5,-1)]))
    for j,B in plans:
        K=B[j]
        others=[T for i,T in enumerate(B) if i!=j]
        own=[(g,-1) for g in K]
        S={atom(own+[(h,1) for h in T if h!=g],c=-1)
             for T in others if len(T)>1 for g in T}
        offers={U for U in TR if any(set(U)<=set(T) for T in others)}
        req={tuple(g for g in K if g!=h) for h in K}
        for U in req-offers:
            S.add(boolean('and',[atom([(ti[V],1),(ti[U],-1)],strict=True) for V in offers]))
        axioms.add(boolean('or',S))
    need(len(axioms)=={2:3699,3:3216}[overlap])
    return axioms
def nega(a):
    if a==BOT:return TOP
    if a==TOP:return BOT
    if a[0]=='q':return ('q',not a[1],tuple(-u for u in a[2]))
    if a[0]=='not':return a[1]
    return ('not',a)
def boolean(o,A):
    if o=='or': unit,absorber=BOT,TOP
    else: unit,absorber=TOP,BOT
    r=set()
    for x in A:
        if x==absorber:return absorber
        if x==unit:continue
        if x[0]==o:r.update(x[1])
        else:r.add(x)
    if len(r)==0:return unit
    if len(r)==1:return next(iter(r))
    return (o,frozenset(r))
def eqlin(v):
    # Equality orientation is immaterial over the reals.
    q=next((u for u in v if u),0)
    if not any(v[:-1]):return TOP if v[-1]==0 else BOT
    return ('eq-linear',v if q>0 else tuple(-u for u in v))

# Independent Fourier-Motzkin refutation for the small local arithmetic obligations.
# Each inequality has form a·x + c >= 0, or > 0 if strict.
@cache
def fm_unsat(low):
    # Most obligations only mention a few of the 57–92 variables. Drop
    # all other coordinates before exact elimination (same feasibility).
    used=sorted({j for strict,v in low for j,x in enumerate(v[:-1]) if x})
    active={}
    def insert(ds,v,strict):
        q=next((abs(u) for u in v[:-1] if u),0)
        if not q:
            return v[-1]<0 or v[-1]==0 and strict
        key=tuple(u/q for u in v)
        ds[key]=ds.get(key,False) or strict
        return False
    for strict,v in low:
        if insert(active,tuple(v[j] for j in used)+(v[-1],),strict):return True
    while active:
        cnt={}
        for v in active:
            for j,x in enumerate(v[:-1]):
                if x:
                    n=cnt.setdefault(j,[0,0])
                    n[int(x<0)]+=1
        i=min(cnt,key=lambda j:(cnt[j][0]*cnt[j][1],-sum(cnt[j]),j))
        nxt={v:s for v,s in active.items() if not v[i]}
        pos=[(v,s) for v,s in active.items() if v[i]>0]
        neg=[(v,s) for v,s in active.items() if v[i]<0]
        need(len(pos)*len(neg)<=100000,'local FM resources exceeded')
        for p,s in pos:
            for n,t in neg:
                vp=p[i]; vn=-n[i]
                v=tuple(a*vn+b*vp if a or b else F(0) for a,b in zip(p,n))
                if insert(nxt,v,s or t):return True
        active=nxt
    return False

def expand(a):
    # DNF conjunctions for the small arithmetic lemmas only. Reject unsupported terms.
    t=a[0]
    if t=='true':return [()]
    if t=='false':return []
    if t=='q':return [(a[1:],)]
    if t=='eq-linear':
        v=a[1]
        return [((False,v),(False,tuple(-u for u in v)))]
    if t=='eq-bool':
        p,q=a[1]
        return expand(boolean('or',[boolean('and',[p,q]),boolean('and',[nega(p),nega(q)])]))
    if t=='not':
        p=a[1]; u=p[0]
        if u=='eq-bool':
            r,s=p[1]
            return expand(boolean('or',[boolean('and',[r,nega(s)]),boolean('and',[nega(r),s])]))
        if u=='eq-linear':
            v=p[1]
            return [((True,v),),((True,tuple(-u for u in v)),)]
        if u=='or':return expand(boolean('and',(nega(q) for q in p[1])))
        if u=='and':return expand(boolean('or',(nega(q) for q in p[1])))
    if t=='or':
        result=[]
        for p in a[1]:
            result.extend(expand(p))
            need(len(result)<=100000,'local DNF resources exceeded')
        return result
    if t=='and':
        rr=[()]
        for p in a[1]:
            rr=[r+c for r in rr for c in expand(p)]
            need(len(rr)<=100000,'local DNF resources exceeded')
        return rr
    raise ValueError(('Unsupported arithmetic formula',a))
def prop_unsat(root):
    """Sound propositional simplification only; linear atoms remain abstract.
    Return True only when a branch closes by normalization/identity in DPLL.
    """
    cap=2000
    def simplify(f,memo):
        if f in memo:return memo[f]
        if f[0] in ('or','and'):
            z=set(simplify(g,memo) for g in f[1])
            if any(nega(g) in z for g in z):return TOP if f[0]=='or' else BOT
            return boolean(f[0],z)
        if f[0]=='not':return nega(simplify(f[1],memo))
        if f[0]=='eq-bool':
            a,b=(simplify(g,memo) for g in f[1])
            if a==b:return TOP
            if a==nega(b):return BOT
            if a==TOP:return b
            if b==TOP:return a
            if a==BOT:return nega(b)
            if b==BOT:return nega(a)
            return 'eq-bool',frozenset((a,b))
        return f
    def visit(f):
        nonlocal cap
        cap-=1
        if cap<0:return False
        if f in (BOT,TOP):return f==BOT
        todo=[f]
        while todo:
            z=todo.pop()
            if z[0] in ('or','and','eq-bool'):todo.extend(z[1])
            elif z[0]=='not':todo.append(z[1])
            elif z not in (BOT,TOP):break
        else:return False
        return visit(simplify(f,{z:TOP,nega(z):BOT})) and visit(simplify(f,{z:BOT,nega(z):TOP}))
    return visit(simplify(root,{}))
def lra_entails(P,T):
    A=boolean('and',list(P)+[nega(T)])
    if prop_unsat(A):return True
    return all(fm_unsat(tuple(sorted(set(c)))) for c in expand(A))


def sortcheck(nodes):
    """Strictly typed, acyclic, binder-free DAG; a term can never depend on a proof."""
    need(type(nodes) is list and nodes,'empty or malformed trace')
    types=[]
    for i,node in enumerate(nodes):
        need(type(node) is list and len(node)==2,'bad node record')
        k,args=node
        need(isinstance(k,str) and type(args) is list,'bad node shape')
        if k=='variable':
            need(len(args)==1 and type(args[0]) is int and 0<=args[0]<DIM,'bad variable')
            t='real'
        elif k=='number':
            need(len(args)==1 and type(args[0]) is str,'number must be exact decimal or rational')
            F(args[0])
            t='real'
        else:
            need(all(type(j) is int and 0<=j<i for j in args),'dependency not backward')
            ts=[types[j] for j in args]
            if k in PROOF_KINDS:
                need(ts and ts[-1]=='bool' and all(u=='proof' for u in ts[:-1]),'invalid proof premises/conclusion')
                t='proof'
            elif k in ('true','false'):
                need(not ts,'Boolean constants have no arguments')
                t='bool'
            elif k in ('<','<=','>','>='):
                need(ts==['real','real'],'expected pair of reals')
                t='bool'
            elif k=='=':
                need(ts in (['real','real'],['bool','bool']),'equality sorts differ')
                t='bool'
            elif k in ('+','-','*','to_real'):
                if k=='+':ok=len(ts)>=2
                elif k=='-':ok=len(ts)>=1
                elif k=='*':ok=len(ts)==2
                else:ok=len(ts)==1
                need(ok and all(u=='real' for u in ts),'ill-typed real arithmetic')
                t='real'
            elif k=='not':
                need(ts==['bool'],'ill-typed negation')
                t='bool'
            elif k in ('and','or'):
                need(len(ts)>=2 and all(u=='bool' for u in ts),'ill-typed connective')
                t='bool'
            else:raise ValueError(('unknown rule or operator',i,k))
        types.append(t)
    return types

class Replay:
    def __init__(self,nodes):
        self.nodes=nodes
        self.types=sortcheck(nodes)
        self.input=base()
        self.fact={}
        self.stats=collections.Counter()
    def node(self,j):
        return self.nodes[j]
    @cache
    def linear(self,j):
        k,args=self.node(j)
        if k=='number':
            need(len(args)==1 and isinstance(args[0],str));return (*ZERO[:-1],F(args[0]))
        if k=='variable':
            need(len(args)==1 and type(args[0]) is int and 0<=args[0]<DIM)
            return tuple(F(q==args[0]) for q in range(DIM+1))
        need(k in ('+','-','*','to_real'),('not real expression',j,k))
        v=[self.linear(i) for i in args]
        if k=='to_real':
            need(len(v)==1);return v[0]
        if k=='+':
            need(len(v)>=2);return tuple(map(sum,zip(*v)))
        if k=='-':
            need(v)
            if len(v)==1:return tuple(-u for u in v[0])
            return tuple(a-sum(b) for a,*b in zip(*v))
        need(len(v)==2)
        a,b=v
        if any(a[:-1]):a,b=b,a
        need(not any(a[:-1]),'nonlinear expression')
        return tuple(a[-1]*u for u in b)
    @cache
    def formula(self,j):
        k,args=self.node(j)
        if k in ('true','false'):
            need(not args);return (k,)
        if k=='not':
            need(len(args)==1);return nega(self.formula(args[0]))
        if k in ('or','and'):
            need(len(args)>=2);return boolean(k,(self.formula(i) for i in args))
        if k in ('<','<=','>','>='):
            a,b=map(self.linear,args)
            v=tuple(x-y for x,y in zip(a,b))
            if k in ('<','<='):v=tuple(-u for u in v)
            strict=k in ('<','>')
            if not any(v[:-1]):
                b=v[-1]>0 if strict else v[-1]>=0
                return TOP if b else BOT
            return ('q',strict,v)
        if k=='=':
            a,b=args
            if self.types[a]=='bool':
                p,q=self.formula(a),self.formula(b)
                if p==q:return TOP
                return ('eq-bool',frozenset((p,q)))
            p,q=self.linear(a),self.linear(b)
            return eqlin(tuple(x-y for x,y in zip(p,q)))
        raise ValueError(('not formula',j,k))
    @cache
    def equivalence(self,j):
        k,(a,b)=self.node(j)
        need(k=='=')
        if self.types[a]=='real':return (self.linear(a),self.linear(b),'real')
        return (self.formula(a),self.formula(b),'bool')
    def eq_to(self,a,b):
        if a==b:return True
        if a[0]=='eq-linear' and b[0]=='eq-linear':
            return a==b
        return lra_entails([a],b) and lra_entails([b],a)
    def congruence(self,target,parents):
        k,(l,r)=self.node(target);need(k=='=')
        if self.equivalence(target)[0]==self.equivalence(target)[1]:return True
        t,a=self.node(l);u,b=self.node(r)
        if t!=u or len(a)!=len(b):return False
        if t in ("number","variable"):return False
        proofs=set()
        for j in parents:
            c,d,kind=self.equivalence(j)
            proofs.add((c,d,kind));proofs.add((d,c,kind))
        for x,y in zip(a,b):
            if x==y:continue
            kind=self.types[x]
            if kind!=self.types[y]:return False
            canon=self.linear if kind=='real' else self.formula
            m,n=canon(x),canon(y)
            if m!=n and (m,n,kind) not in proofs:return False
        return True
    def run(self):
        for i,(rule,args) in enumerate(self.nodes):
            t=self.types[i]
            if t=='real':
                self.linear(i)
                continue
            if t=='bool':
                self.formula(i)
                continue
            self.stats[rule]+=1
            out=args[-1]; pre=args[:-1]
            A=self.formula(out)
            h=(frozenset().union(*(self.fact[j][1] for j in pre)) if pre else frozenset())
            P=[self.fact[j][0] for j in pre]
            try:
                if rule=='asserted':
                    need(not pre and A in self.input,('not from regenerated input',A))
                elif rule=='hypothesis':
                    need(not pre);h=frozenset((A,))
                elif rule=='th-lemma':
                    need(lra_entails([self.formula(j) for j in P],A),'invalid theory inference')
                elif rule=='unit-resolution':
                    need(pre)
                    f=[self.formula(j) for j in P]
                    # First replay at the immediate syntax tree. A unit may remove
                    # a nested OR that normalization flattens, leaving a syntactically
                    # different output with the same associative disjuncts.
                    head=P[0]
                    k0,raw_head=self.node(head)
                    raw_clauses=[self.formula(j)for j in raw_head] if k0=='or' else [f[0]]
                    raw_keep=list(raw_clauses)
                    ok=True
                    for unit in f[1:]:
                        neg=nega(unit)
                        if neg not in raw_keep:
                            ok=False
                            break
                        raw_keep.remove(neg)
                    ok=ok and A==boolean('or',raw_keep)
                    # On normalized semantics a negated OR kills all its arms;
                    # it is also safe to ignore any units not needed to derive A.
                    if not ok:
                        premises=set(f[0][1]) if f[0][0]=='or' else {f[0]}
                        removed=set()
                        for unit in f[1:]:
                            neg=nega(unit)
                            removed.update(neg[1] if neg[0]=='or' else {neg})
                        left=premises-removed
                        right=A[1] if A[0]=='or' else set() if A==BOT else {A}
                        ok=A==TOP or left<=right
                    if not ok:
                        # Prove each remaining top-level arm implies the
                        # claimed output under the other premises. Split only
                        # the head, avoiding a Cartesian DNF explosion.
                        T=[d for d in raw_clauses if d not in removed]
                        ok=all(d in right or lra_entails([d]+f[1:],A)for d in T)
                    need(ok,'cannot verify unit-resolution entailment')
                elif rule=='lemma':
                    need(len(P)==1 and self.formula(P[0])==BOT)
                    # If the proof of contradiction assumes H, learn a clause
                    # containing every negated member of H (possibly weakened).
                    discharged=boolean('or',(nega(p) for p in h))
                    exact_subset= (discharged[1] if discharged[0]=='or' else {discharged}).issubset(A[1] if A[0]=='or' else {A})
                    need(A==TOP or discharged==A or exact_subset or lra_entails([discharged],A),'undischarged hypotheses')
                    h=frozenset()
                elif rule=='def-axiom':
                    need(not P)
                    need(lra_entails([],A),'invalid definitional axiom')
                elif rule=='rewrite':
                    need(not P)
                    l,r,t=self.equivalence(out)
                    need(l==r or t=='bool' and self.eq_to(l,r),('unsupported rewrite',l,r))
                elif rule=='trans':
                    need(len(P)==2)
                    a,b,t=self.equivalence(P[0]);c,d,u=self.equivalence(P[1]);f,g,v=self.equivalence(out)
                    need(t==u==v and a==f and b==c and d==g,('not transitive',a,b,c,d,f,g))
                elif rule=='monotonicity':
                    need(self.congruence(out,P),'invalid congruence')
                elif rule=='mp':
                    need(len(P)==2)
                    a,b,t=self.equivalence(P[1])
                    need(t=='bool' and self.formula(P[0])==a and A==b,'incorrect modus ponens')
                elif rule=='not-or-elim':
                    need(len(P)==1)
                    a=self.formula(P[0])
                    need(a[0]=='not' and a[1][0]=='or' and nega(A) in a[1][1],'invalid not-or-elim')
            except ValueError as err:
                raise ValueError((i,rule,len(pre),str(err)[:300])) from err
            self.fact[i]=(out,h)
        i=len(self.nodes)-1
        need(i in self.fact and self.formula(self.fact[i][0])==BOT and not self.fact[i][1],'root not an unconditional contradiction')
        return self.stats

if __name__=='__main__':
    replay=Replay(json.load(sys.stdin))
    print(f'PASS: {len(replay.nodes)} DAG nodes; {sum(replay.run().values())} checked proof rules')
    print(dict(replay.stats))
