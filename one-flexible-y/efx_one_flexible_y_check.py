#!/usr/bin/env python3
"""Exact local implications for the 3+1 flexible-row note; requires libz3.so.4."""
from itertools import combinations, permutations
import ctypes as ct
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O")
lib=ct.CDLL("libz3.so.4")
ptr,cs=ct.c_void_p,ct.c_char_p
def api(name,restype,*args):
    f=getattr(lib,"Z3_"+name)
    f.argtypes=args
    f.restype=restype
    return f
cfg=api("mk_config",ptr)()
ctx=api("mk_context",ptr,ptr)(cfg)
api("del_config",None,ptr)(cfg)
ev=api("eval_smtlib2_string",cs,ptr,cs)
def run(cmd): return ev(ctx,cmd.encode()).decode().strip()
def op(o,*args): return "("+o+" "+" ".join(args)+")"
def AND(*args): return op("and",*args) if args else "true"
def OR(*args): return op("or",*args) if args else "false"
def NOT(f): return op("not",f)
def ge(a,b): return op(">=",a,b)
def gt(a,b): return op(">",a,b)
def eq(a,b): return op("=",a,b)
def subs(W,n): return ["".join(T) for T in combinations(W,n)]
def trim(W): return [W.replace(g,"") for g in W]
def v(i,S):
    assert len(set(S))==len(S)
    return op("+",*(i+g for g in S)) if len(S)>1 else (i+S if S else "0")
def tops(i,Q,*blocks): return AND(*(ge(v(i,Q),v(i,R)) for R in blocks))
def accept(i,Q,*blocks): return tops(i,Q,*(U for R in blocks for U in trim(R)))
def charged(i,W): return gt(v(i,W),"1")
def cap(i,W): return AND(*(ge("1",v(i,T)) for T in trim(W)))
def caps(W): return AND(*(cap(i,W) for i in rows))
def over(i,W,*L): return OR(*(AND(*(gt(v(i,T),v(i,R)) for R in L)) for T in trim(W)))
def efx(f):
    assert set(f)==set(rows) and all(f.values()) and sorted("".join(f.values()))==sorted(goods)
    tests=[ge(v(i,S),v(i,T)) for i,S in f.items() for j,R in f.items() if i!=j for T in trim(R)]
    assert len(tests)==30
    return AND(*tests)
rows="ABCD"
A,B,C,D=rows
x,y="xy"
N="abcdefpq"
goods=N+x+y
xs=[i+g for i in rows for g in goods]
base=["(set-logic QF_LRA)"]
for var in xs:
    base+=["(declare-const "+var+" Real)",op("assert",ge(var,"0")),op("assert",ge("1",var))]
for i in rows:
    base+=[op("assert",eq(v(i,y if i==D else x),"1"))]
    base += [op("assert",ge("1",v(i,H))) for H in subs(N,2)]
for g in N: base += [op("assert",ge(v(A,y+g),"1"))]
assert not run("\n".join(base))
cnt=Counter()
ok=Counter()
def check(name,G,claim):
    cnt[name]+=1
    head=run("(push) "+op("assert",AND(*G))+" (check-sat)")
    assert head in ("sat","unsat")
    ok[name]+=head=="sat"
    answer=run(op("assert",NOT(claim))+" (check-sat)")
    if answer!="unsat":
        print("Failure",name,cnt[name],answer,run("(get-value ("+" ".join(xs)+"))"))
        raise AssertionError
    assert not run("(pop)")

# Consequences of normalization, no small pair.
check("flex",[],tops(A,y,*N))
for n in range(1,9):
    T=N[:n]
    check("flex",[NOT(charged(A,T))],accept(A,y,T))
def w(H):return op("ite",ge(v(B,H),v(C,H)),v(B,H),v(C,H))
for n in range(1,8):
    Y,Z=N[:n],N[n:]
    cut=[ge(w(Y),w(t)) for t in trim(Z)]+[ge(w(Z),w(t)) for t in trim(Y)]
    check("1 cut",cut+[caps(Y),caps(Z)],OR(efx({A:x,D:y,B:Y,C:Z}),efx({A:x,D:y,B:Z,C:Y})))
    for m in range(3,n):
        T=Y[:m];U=N[m:];p=U[-1];Q=U[:-1]
        h=cut+[caps(T),caps(U),ge(v(B,Z),v(C,Z))]
        check("1 attaining",h,tops(B,U,T))
        check("1 A",h+[charged(A,T)],efx({A:T,B:U,C:x,D:y}))
        h+=[NOT(charged(A,T)),charged(D,T)]
        check("1 D",h+[accept(A,y,U)],efx({A:y,B:U,C:x,D:T}))
        # The chooser need not be the one attaining w(Z).
        h=[caps(T),caps(U),charged(D,T),NOT(charged(A,T)),gt(v(A,Q),v(A,y))]
        for a,b,d in [(Q,T,y+p),(y+p,Q,T),(Q,y+p,T)]:
            check("1 final",h+[tops(B,b,T,Q,y+p)],efx({A:a,B:b,C:x,D:d}))
# Simple small pairs.
for n,m in [(3,3),(3,4),(4,3)]:
    S=N[:n];R=N[n:n+m];P=N[n+m:]
    for i,j in permutations(rows,2):
        h=[caps(S),caps(R),charged(i,S),charged(j,R)]
        if {i,j}=={A,D}:
            if n+m!=7:continue
            for b in [S,R,y+P]:
                check("2 AD choice",h+[tops(B,b,S,R,y+P)],efx({B:b,C:x,i:S if b!=S else y+P,j:R if b!=R else y+P}))
        else:
            t=D if D not in (i,j) else A
            l=next(k for k in rows if k not in (i,j,t))
            check("2 other",h,efx({i:S,j:R,t:y+P[0],l:x+P[1:]}))
# Two disjoint triples, each with 2 spare labels.
S,R,p,q="abc","def","p","q"
u=y+p+q
G=[charged(A,S),charged(D,R)]
for i,j in permutations(B+C):
    for g,h in permutations(p+q):
        check("2a early",G+[ge(v(i,y+g),"1")],efx({A:S,D:R,i:y+g,j:x+h}))
G += [gt("1",v(i,y+e)) for e in p+q for i in B+C]
G += [cap(i,H+e) for i in B+C for H in (S,R) for e in p+q]
G += [accept(i,H,H+e) for i,H in [(A,S),(D,R)] for e in p+q]
for b in [S,R,u]:
    check("2a neither",G+[accept(A,S,u),accept(D,R,u),tops(B,b,S,R,u)],efx({B:b,C:x,A:u if b==S else S,D:u if b==R else R}))
for I,J,H,K in [(A,D,S,R),(D,A,R,S)]:
    h=G+[NOT(accept(J,K,u)),tops(J,q,p)]
    check("2a weak",h,gt(v(J,y+q),v(J,K)))
    t=accept(I,H,K+p)
    for b,i,j,extra in [(y+q,H,K+p,[]),(K+p,H,y+q,[]),(H,y+q,K+p,[accept(I,y+q,K+p)]),(H,K+p,y+q,[NOT(accept(I,y+q,K+p))])]:
        check("2a test 1",h+[t,tops(B,b,H,K+p,y+q)]+extra,efx({I:i,J:j,B:b,C:x}))
    for b,i,j in [(y+q,H+p,K),(H+p,K,y+q),(K,H+p,y+q)]:
        check("2a test 2",h+[tops(I,K,H),accept(J,K,H+p),tops(B,b,H+p,K,y+q)],efx({I:i,J:j,B:b,C:x}))
    h+=[accept(I,H,u),NOT(t)]
    if I==D:check("2a D nonweak",h,gt(v(I,K),v(I,H)))
    for T in trim(H+p):
        assert not set(K)&set(T)
        check("2a swap",h+[gt(v(I,K),v(I,H)),gt(v(J,T),v(J,K))],AND(charged(I,K),charged(J,T),gt(op("+",v(I,K),v(J,T)),op("+",v(I,H),v(J,K)))))
# The weak/weak case tests simultaneous moves for each pair of trims.
for a in p+q:
    for j in trim(R+p):
        for k in trim(S+a):
            h=[charged(A,S),charged(D,R),tops(D,q,p),tops(A,q if a==p else p,a),gt(v(A,j),v(A,S)),gt(v(D,k),v(D,R))]
            jj=j if not set(j)&set(k) else j.replace(p,q)
            assert not set(jj)&set(k) and len(k)==len(jj)==3
            check("2a simultaneous",h,AND(gt(v(A,jj),v(A,S)),gt(v(D,k),v(D,R)),charged(A,jj),charged(D,k)))
# Section 2b. The weak D orientation; V exceeds A(S) with A(R)<=A(S).
G += [NOT(accept(D,R,u)),tops(D,q,p),accept(A,S,u),tops(A,S,R),NOT(accept(A,S,R+p))]
check("2b V exists",G,OR(*(gt(v(A,R.replace(r,"")+p),v(A,S)) for r in R)))
for r in R:
    V=R.replace(r,"")+p
    # Exclusion of distinct supporters / simultaneous-improvement condition.
    h=G+[gt(v(A,V),v(A,S))]
    for T in trim(S+r)+trim(S+q):
        assert not set(V)&set(T)
        check("2b max",h+[gt(v(D,T),v(D,R))],AND(charged(A,V),charged(D,T),gt(op("+",v(A,V),v(D,T)),op("+",v(A,S),v(D,R)))))
    h += [accept(D,R,S+r,S+q),cap(C,S+r)]
    check("2b bounds",h,AND(gt(v(A,p),v(A,r)),accept(A,S,S+r),accept(D,R,S+p),tops(D,y+r,R)))
    for b,d in [(R,y+q),(y+q,R)]:
        check("2b first",h+[tops(B,b,R,y+q),accept(B,b,S+p)],efx({A:S+p,B:b,C:x,D:d}))
    h += [over(B,S+p,R,y+q)]
    for b,a in [(S+r,V),(V,S+r)]:
        check("2b second",h+[tops(B,b,S+r,V),tops(B,b,y,q)],efx({A:a,B:b,C:x,D:y+q}))
    h += [over(B,y+q,S+r,V)]
    check("2b q",h+[tops(B,q,y)],efx({A:V,B:S+q,D:y+r,C:x}))
    h += [gt(v(B,y),v(B,q))]
    check("2b y",h,AND(gt(v(B,p),v(B,q)),accept(B,y+p,S+p,S+q),tops(B,y+p,R),efx({A:S+q,B:y+p,C:x,D:R})))
# Sole supporters. Enumerate the supported rows and sizes of both sides.
p=N[-1]; W=N[3:];V=N[:3];Q=W[:-1]
for r,s in permutations(rows,2):
    h=[charged(r,W),charged(r,V),accept(r,V,W),accept(r,W,V),charged(s,Q)]+[cap(i,Q) for i in rows if i!=r]
    if {r,s}=={A,D}:
        for b,u,t,more in [(y+p,V,Q,[]),(Q,V,y+p,[]),(V,y+p,Q,[accept(r,y+p,Q)]),(V,Q,y+p,[NOT(accept(r,y+p,Q))])]:
            check("3 AD",h+[tops(B,b,Q,V,y+p)]+more,efx({B:b,C:x,r:u,s:t}))
    else:
        z=D if D not in (r,s) else A
        l=next(k for k in rows if k not in (r,s,z))
        check("3 other",h,efx({r:V,s:Q,z:y+p,l:x}))
for n in (3,4,5):
    W=N[:n];V=N[n:]
    for r in rows:
        h=[charged(r,W),charged(r,V),accept(r,V,W),accept(r,W,V)]+[cap(i,T) for T in (W,V) for i in rows if i!=r]
        if r!=D:
            for j,k in permutations([i for i in "ABC" if i!=r]):
                check("3 residual",h+[tops(j,W,V)],efx({D:y,r:V,j:W,k:x}))
        else:
            check("3 D singleton",h+[tops(A,W,V),accept(B,y,W,V)],efx({D:V,A:W,B:y,C:x}))
            for p in W:
                Q=W.replace(p,"")
                check("3 D trim",h+[gt(v(B,Q),v(B,y)),accept(B,Q,W,V)],efx({D:V,B:Q,A:y+p,C:x}))
for k in cnt: print(k,cnt[k],ok[k])
print("total",sum(cnt.values()),sum(ok.values()))
api("del_context",None,ptr)(ctx)
