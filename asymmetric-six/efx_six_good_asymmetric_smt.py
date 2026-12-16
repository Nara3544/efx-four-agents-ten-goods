#!/usr/bin/env python3
# Independent formula generator; requires libz3 at run time (ctypes, no Python packages).
# Exit result -1 means UNSAT. MODE=noenvy and MODE=min challenge the positive theorem.
import ctypes as C, itertools as I, os
L=C.CDLL('libz3.so.4')
p=C.c_void_p; s=C.c_char_p; zint=C.c_int
def bound(name, ar, ret):
 f=getattr(L,name); f.argtypes=ar; f.restype=ret; return f
cfg=bound('Z3_mk_config',[],p)()
bound('Z3_set_param_value',[p,s,s],None)(cfg,b'timeout',str(int(os.environ.get('MS','120000'))).encode())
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
mode=os.environ.get('MODE','min')
use=set(map(int,os.environ.get('CORE','').split()))
if mode not in ('min','noenvy','2min'):raise ValueError(mode)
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
    if mode=='noenvy': Q+=['(< %s %s)'%(val(1,G[1]),val(1,G[0]))]
    elif mode=='min' and len(G[0])>1: Q+=['(< %s (+ %s %s))'%(val(1,G[1]),val(1,G[0][1:]),V[1][0])]
    elif mode=='2min': Q+=['(< %s (+ %s (* 2 %s)))'%(val(1,G[1]),val(1,G[0][1:]),V[1][0])]
    if not use or n in use:
        P+=['(assert (or '+' '.join(Q)+'))']
assert n==1560
load(ctx,solver,'\n'.join(P).encode())
print('solve',mode,n,'selected',len(use) if use else n,flush=True)
res=solve(ctx,solver)
print('result',res,flush=True)
if res==1:print(getstr(ctx,getm(ctx,solver)).decode(),flush=True)
if res==0:print(getwhy(ctx,solver).decode(),flush=True)
