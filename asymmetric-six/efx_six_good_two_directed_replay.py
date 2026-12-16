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

pat=os.environ.get('PAT','single')
E={
 'single':[(1,0)],
 'doubleout':[(1,0),(1,2)],
 'doublein':[(1,0),(2,0)],
 'disjoint':[(1,0),(2,3)],
 'chain':[(1,0),(0,2)],
 'mutual':[(1,0),(0,1)],
}[pat]
num=0
for alloc in I.product(range(4),repeat=6):
    if len(set(alloc))<4:continue
    num+=1
    G=[[j for j,i in enumerate(alloc) if i==k] for k in range(4)]
    Q=[]
    for i in range(4):
        own=val(i,G[i])
        for k in range(4):
            if i==k or len(G[k])==1:continue
            Q.extend('(< %s %s)'%(own,val(i,[j for j in G[k] if j!=g])) for g in G[k])
    Q.extend('(< %s %s)'%(val(i,G[i]),val(i,G[j])) for i,j in E)
    P+=['(assert (or '+' '.join(Q)+'))']
assert num==1560
load(ctx,solver,'\n'.join(P).encode())
res=solve(ctx,solver)
print('result',pat,num,res,flush=True)
if res==1:print(getstr(ctx,getm(ctx,solver)).decode(),flush=True)
if res==0:print(getwhy(ctx,solver).decode(),flush=True)
expected=1 if pat=='mutual' else -1
if res!=expected:raise SystemExit('Unexpected result')
