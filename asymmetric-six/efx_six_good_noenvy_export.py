#!/usr/bin/env python3
# Untrusted certificate generation for six-good EFX₀ plus directed no-envy.
# Requires libz3 only to produce a candidate trace; the separate kernel does not import it.
import ctypes as C, itertools as I, os, sys
L=C.CDLL('libz3.so.4')
p=C.c_void_p; s=C.c_char_p; zint=C.c_int
def bound(name, ar, ret):
 f=getattr(L,name); f.argtypes=ar; f.restype=ret; return f
cfg=bound('Z3_mk_config',[],p)()
bound('Z3_set_param_value',[p,s,s],None)(cfg,b'timeout',str(int(os.environ.get('MS','120000'))).encode())
bound('Z3_set_param_value',[p,s,s],None)(cfg,b'proof',b'true')
ctx=bound('Z3_mk_context',[p],p)(cfg)
solver=bound('Z3_mk_solver',[p],p)(ctx)
bound('Z3_solver_inc_ref',[p,p],None)(ctx,solver)
load=bound('Z3_solver_from_string',[p,p,s],None)
solve=bound('Z3_solver_check',[p,p],zint)
getm=bound('Z3_solver_get_model',[p,p],p)
getwhy=bound('Z3_solver_get_reason_unknown',[p,p],s)
getstr=bound('Z3_model_to_string',[p,p],s)
V=[['v%d%d'%(i,j) for j in range(6)] for i in range(4)]
def val(i,S):
    S=[V[i][j] for j in S]
    if len(S)<2:return S[0] if S else '0'
    return '(+ '+' '.join(S)+')'
P=['(declare-fun %s () Real)'%g for row in V for g in row]
P+=['(assert (> %s 0))'%g for row in V for g in row]
P+=['(assert (= %s 1))'%val(i,list(range(6))) for i in range(4)]
P+=['(assert (<= %s %s))'%(a,b) for a,b in zip(V[1],V[1][1:])]
mode='noenvy'
n=0
for alloc in I.product(range(4),repeat=6):
    if len(set(alloc))<4:continue
    n+=1
    G=[[j for j,i in enumerate(alloc) if i==k] for k in range(4)]
    Q=[]
    for i in range(4):
        own=val(i,G[i])
        for k in range(4):
            if i==k or len(G[k])==1:continue
            Q.extend('(< %s %s)'%(own,val(i,[j for j in G[k] if j!=g])) for g in G[k])
    Q+=['(< %s %s)'%(val(1,G[1]),val(1,G[0]))]
    P+=['(assert (or '+' '.join(Q)+'))']
assert n==1560
load(ctx,solver,'\n'.join(P).encode())
print('solve',mode,n,file=sys.stderr,flush=True)
res=solve(ctx,solver)
print('result',res,file=sys.stderr,flush=True)
if res==1:print(getstr(ctx,getm(ctx,solver)).decode(),file=sys.stderr,flush=True)
if res==0:print(getwhy(ctx,solver).decode(),file=sys.stderr,flush=True)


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
sys.setrecursionlimit(10000)
def encode(n):
 if n in seen:return seen[n]
 if isnum(ctx,n):
  k='number'; a=[numeral(ctx,n).decode()]
 elif astkind(ctx,n)==1:
  fd=getdecl(ctx,n)
  k=strname(ctx,declname(ctx,fd)).decode()
  ar=appnum(ctx,n)
  if ar==0 and k.startswith('v'):
   i,j=map(int,k[1:]);k='variable';a=[6*i+j]
  else:a=[encode(apparg(ctx,n,i)) for i in range(ar)]
 else:raise ValueError(('Unknown AST class',astkind(ctx,n)))
 idx=len(nodes)
 nodes.append((k,a));seen[n]=idx
 return idx
encode(dag)
assert len(nodes)>0
json.dump(nodes,sys.stdout,separators=(',',':'))
print()
