#!/usr/bin/env python3
"""Independent rational-and-propositional kernel for the shared-tier 10-good UNSAT trace.
No calls to Z3 or external packages. Reads a JSON proof from stdin.
Usage: python3 efx_tier_kernel.py < proof.json
Adapted from efx_six_good_noenvy_kernel.py; the regenerated input and dimension differ.
"""
from fractions import Fraction as F
from functools import cache
from itertools import combinations
import collections, json, sys

ZERO=(F(0),)*21
BOT=('false',)
TOP=('true',)
PROOF_KINDS={'asserted','hypothesis','th-lemma','unit-resolution','lemma','rewrite','trans','monotonicity','mp','not-or-elim'}

def need(b,why='invalid proof'):
    if not b:
        raise ValueError(why)

def base():
    CORNER_TYPES=(((3,2,1),(4,3,1),(5,3,1)),((4,2,1),(5,3,1),(6,3,1)),((3,2,1),(4,2,1),(5,3,1)))
    TESTS={'middle':((2,2),61700,30850,30430,290),'midlow':((2,0),58780,58780,33430,280),
           'midup':((2,1),53180,53180,30070,270)}
    cats,N1,NS,NC,NG=TESTS[sys.argv[1]]
    cs=tuple(CORNER_TYPES[i] for i in cats)
    validated={}
    G=set(range(10))
    shapes={(2,2,3,3),(1,3,3,3),(1,2,3,4),(2,2,2,4),(1,1,4,4)}
    def atom(i,P,Q,gap=0):
        w=list(ZERO)
        for g in P:w[10*i+g]+=1
        for g in Q:w[10*i+g]-=1
        w[-1]=-gap
        return ('q',False,tuple(w))
    S={atom(i,[g],[])for i in range(2)for g in G}
    for U in ((1,2,3,4),(5,6,7,8,9)):
        for i,j in combinations(U,2): S.add(atom(0,[i],[j]))
    need(len(S)==36)
    def exact(U,c):return sum(c[g]for g in U)
    def trims(U,c):return exact(U,c)-min(c[g]for g in U)
    n0=0;n1=0;seen=set()
    el=[]
    for b in range(1024):
        vec=tuple(g for g in range(10)if b>>g&1)
        el.append(vec)
    bits={frozenset(v):sum(1<<g for g in v)for v in el}
    @cache
    def cached_atom(a,u,v):
        return atom(a,el[u],el[v],1)

    for k in range(1,5):
      for u in combinations(range(10),k):
       U=set(u)
       R=G-U
       for l in range(1,5):
        if k+l>8:continue
        for v in combinations(sorted(R),l):
         V=set(v)
         R2=R-V
         for m in range(1,min(5,len(R2))):
          n=len(R2)-m
          if tuple(sorted((k,l,m,n)))not in shapes:continue
          for w in combinations(sorted(R2),m):
           W=set(w);Z=R2-W
           P=(U,V,W,Z);n0+=1
           sig=tuple((int(0 in B),sum(1<=g<=4 for g in B),sum(5<=g<=9 for g in B))for B in P)
           if sig not in validated:
            validated[sig]=all(sum(c[t]*(sig[i][t]-sig[j][t]+int(t==g)) for t in range(3))>=0
                               for i in (0,1) for c in cs[i] for j in range(4) if i!=j
                               for g in range(3) if sig[j][g])
           if not validated[sig]:continue
           n1+=1
           key=tuple(tuple(sorted(B)) for B in P)
           if cats[0]==cats[1]:
            key=tuple(sorted(key[:2]))+key[2:]
           if key in seen:continue
           seen.add(key)
           C=set()
           for q in (2,3):
            for h in range(4):
             if q==h or len(P[h])<2:continue
             for g in P[h]:C.add(cached_atom(q-2,bits[frozenset(P[h])]^(1<<g),bits[frozenset(P[q])]))
           S.add(boolean('or',C))
    need(n0==634200 and n1==N1 and len(seen)==NS and len(S)==NC+36 and sum(validated.values())==NG)
    return S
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
    active={}
    def insert(ds,v,strict):
        q=next((abs(u) for u in v[:-1] if u),0)
        if not q:
            return v[-1]<0 or v[-1]==0 and strict
        key=tuple(u/q for u in v)
        ds[key]=ds.get(key,False) or strict
        return False
    for strict,v in low:
        if insert(active,v,strict):return True
    while active:
        def priority(idx):
            p=sum(v[idx]>0 for v in active)
            n=sum(v[idx]<0 for v in active)
            return (p*n,-p-n,idx)
        _,_,i=min(priority(i) for i in range(20) if any(v[i] for v in active))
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
def lra_entails(P,T):
    return all(fm_unsat(tuple(sorted(set(c)))) for c in expand(boolean('and',list(P)+[nega(T)])))

def sortcheck(nodes):
    """Strictly typed, acyclic, binder-free DAG; a term can never depend on a proof."""
    need(type(nodes) is list and nodes,'empty or malformed trace')
    types=[]
    for i,node in enumerate(nodes):
        need(type(node) is list and len(node)==2,'bad node record')
        k,args=node
        need(isinstance(k,str) and type(args) is list,'bad node shape')
        if k=='variable':
            need(len(args)==1 and type(args[0]) is int and 0<=args[0]<20,'bad variable')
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
            need(len(args)==1 and type(args[0]) is int and 0<=args[0]<20)
            return tuple(F(q==args[0]) for q in range(21))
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
                    premises= f[0][1] if f[0][0]=='or' else {f[0]}
                    need(all(nega(p) in premises for p in f[1:]),('not unit complement',f))
                    need(A==boolean('or',premises-{nega(p) for p in f[1:]}),('wrong resolvent',f,A))
                elif rule=='lemma':
                    need(len(P)==1 and self.formula(P[0])==BOT)
                    # If the proof of contradiction assumes H, learn a clause
                    # containing every negated member of H (possibly weakened).
                    need(A==TOP or {nega(p) for p in h}.issubset(A[1] if A[0]=='or' else {A}),('undischarged hypotheses',h,A))
                    h=frozenset()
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
                raise ValueError((i,rule,len(pre),err.args)) from err
            self.fact[i]=(out,h)
        i=len(self.nodes)-1
        need(i in self.fact and self.formula(self.fact[i][0])==BOT and not self.fact[i][1],'root not an unconditional contradiction')
        return self.stats

if __name__=='__main__':
    replay=Replay(json.load(sys.stdin))
    print(f'PASS: {len(replay.nodes)} DAG nodes; {sum(replay.run().values())} checked proof rules')
    print(dict(replay.stats))
