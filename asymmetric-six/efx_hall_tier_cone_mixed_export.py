"""Untrusted trace exporter: complete EFX0 in one common-tier chamber."""
import sys,itertools as it,ctypes as C,time
import os
def instance():
    high1,high2=9,11
    values=(high1,)+(6,)*4+(2,)*5
    sec=(high2,)+(6,)*4+(2,)*5
    known=lambda i,g:(values if i==0 else sec)[g]
    high=5
    V=tuple(range(4));R=tuple(range(1,10));G=tuple(range(10));N=0
    L=['(set-logic QF_LRA)']
    for i in (2,3):
        for g in G:L += [f'(declare-const x{i}{g} Real)',f'(assert (>= x{i}{g} 0))']
    for U in ((1,2,3,4),(5,6,7,8,9)):
        for q,h in it.combinations(U,2):L+= [f'(assert (>= x2{q} x2{h}))']
    def val(i,B,e=''):
        F=[f'x{i}{g}'for g in B]+([e]if e else [])
        return '(+ '+' '.join(F)+')' if len(F)>1 else F[0] if F else '0'
    candidates=[]
    for sizes in [(2,2,3,3),(1,3,3,3),(1,2,3,4),(2,2,2,4),(1,1,4,4)]:
      for S in set(it.permutations(sizes)):
        for B in it.combinations(G,S[0]):
          R0=tuple(g for g in G if g not in B)
          for C in it.combinations(R0,S[1]):
            R1=tuple(g for g in R0 if g not in C)
            for D in it.combinations(R1,S[2]):
              E=tuple(g for g in R1 if g not in D)
              candidates.append((B,C,D,E))
    domains={}
    for P in candidates:
        if any(sum(known(i,g)for g in P[i])<max(sum(known(i,g)for g in Q if g!=h)for j,Q in enumerate(P)if j!=i for h in Q)for i in (0,1)):continue
        known_cover=(P[0],P[1])
        # Preserve ordered outsider blocks and the observer trim requirements of the two known owners.
        key=(P[2],P[3],known_cover)
        domains[key]=P
    N0=len(domains)
    # Candidate rejection described by the two outsider rows independently.
    # If two candidates have identical outsider-criteria clauses, retain just one.
    clauses=set()
    def knownwords(Q):
        return [tuple(g for g in Q if g!=h)for h in Q] if len(Q)>1 else []
    def less(i,x,y):
        return ('<=',i,tuple(x),tuple(y))
    for P in domains.values():
        F=[]
        for i in (2,3):
            for j in V:
                if i==j:continue
                F.extend(less(i,P[i],z)for z in knownwords(P[j]))
        clauses.add(frozenset(F))
    for C in sorted(clauses,key=lambda c:(len(c),tuple(sorted(c)))):
       F=[f'(<= {val(i,a,"1")} {val(i,b)})' for _,i,a,b in sorted(C)]
       L+=['(assert (or '+' '.join(F)+'))']
       N+=1
    assert len(domains)==50020 and len(clauses)==N==32830
    return '\n'.join(L).encode(),N

code,N=instance()
L=C.CDLL('libz3.so.4')
p=C.c_void_p; s=C.c_char_p; zint=C.c_int
def bound(name, ar, ret):
 f=getattr(L,name); f.argtypes=ar; f.restype=ret; return f
cfg=bound('Z3_mk_config',[],p)()
bound('Z3_set_param_value',[p,s,s],None)(cfg,b'timeout',str(int(os.environ.get('MS','900000'))).encode())

bound('Z3_set_param_value',[p,s,s],None)(cfg,b'proof',b'true')
ctx=bound('Z3_mk_context',[p],p)(cfg)
solver=bound('Z3_mk_solver',[p],p)(ctx)
bound('Z3_solver_inc_ref',[p,p],None)(ctx,solver)
load=bound('Z3_solver_from_string',[p,p,s],None)
solve=bound('Z3_solver_check',[p,p],zint)
getm=bound('Z3_solver_get_model',[p,p],p)
getwhy=bound('Z3_solver_get_reason_unknown',[p,p],s)
getstr=bound('Z3_model_to_string',[p,p],s)

load(ctx,solver,code)
print('solve fixed common-tier',N,file=sys.stderr,flush=True)
t=time.monotonic()
res=solve(ctx,solver)
print('result',res,'elapsed',round(time.monotonic()-t,3),file=sys.stderr,flush=True)
if res==0:print(getwhy(ctx,solver).decode(),file=sys.stderr)
if res!=-1:raise SystemExit('unsat proof unavailable')

import json,sys
b=bound
dag=b('Z3_solver_get_proof',[p,p],p)(ctx,solver)
appnum=b('Z3_get_app_num_args',[p,p],C.c_uint)
apparg=b('Z3_get_app_arg',[p,p,C.c_uint],p)
getdecl=b('Z3_get_app_decl',[p,p],p)
declname=b('Z3_get_decl_name',[p,p],p)
strname=b('Z3_get_symbol_string',[p,p],s)
astkind=b('Z3_get_ast_kind',[p,p],zint)
isnum=b('Z3_is_numeral_ast',[p,p],C.c_bool)
numeral=b('Z3_get_numeral_string',[p,p],s)
seen={};nodes=[]
sys.setrecursionlimit(100000)
def encode(n):
 if n in seen:return seen[n]
 if isnum(ctx,n):
  k='number'; a=[numeral(ctx,n).decode()]
 elif astkind(ctx,n)==1:
  fd=getdecl(ctx,n)
  k=strname(ctx,declname(ctx,fd)).decode()
  ar=appnum(ctx,n)
  if ar==0 and k.startswith('x'):
   i,j=map(int,k[1:]);k='variable';a=[10*(i-2)+j]
  else:a=[encode(apparg(ctx,n,i)) for i in range(ar)]
 else:raise ValueError(('Unknown AST class',astkind(ctx,n)))
 idx=len(nodes)
 nodes.append((k,a));seen[n]=idx
 return idx
encode(dag)
assert len(nodes)>0
json.dump(nodes,sys.stdout,separators=(',',':'))
print()
