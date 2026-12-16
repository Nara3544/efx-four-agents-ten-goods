"""Untrusted proof generator for complete EFX0 + directed protections.
Usage: python efx_masks_export.py 01,02,31 [full|trim|half|weighted] [timeout_ms = 300000] [sort_row=0]
Requires a dynamic libz3.so.4, no Python-Z3 package.
"""
import sys, itertools as it, ctypes as ct, time
from collections import Counter

agents = tuple(range(4))
goods = tuple(range(6))
def shapes():
    # Choose unordered blocks by fixing the least unassigned item in each.
    def rec(gs, k):
        if k == 1:
            yield (tuple(gs),)
            return
        for n in range(len(gs)-k+1):
            for rest in it.combinations(gs[1:], n):
                b = (gs[0],) + rest
                for bs in rec(tuple(g for g in gs if g not in b), k-1):
                    yield (b,)+bs
    return list(rec(goods, 4))
def allocations():
    U=shapes()
    assert len(U)==65
    assert Counter(tuple(sorted(map(len,u))) for u in U)=={(1,1,2,2):45, (1,1,1,3):20}
    for u in U: yield from it.permutations(u)

def parse(s):
    E=frozenset((int(ij[0]),int(ij[1])) for ij in s.split(','))
    assert E <= set(it.permutations(agents,2))
    return E
def solve(s,mode='full',timeout='300000',sortrow='0'):
    E=parse(s)
    r=int(sortrow)
    assert mode in ('full','trim','half','weighted')
    L=['(set-logic QF_LRA)']
    for i in agents:
        # Positive values >=1 by simultaneous scaling of each row.
        for g in goods:
            L += [f'(declare-const x{i}{g} Real)',f'(assert (>= x{i}{g} 1))']
        if r == i:
            L += [f'(assert (>= x{i}{g} x{i}{g+1}))' for g in goods[:-1]]
        if mode in ('trim','half'):
            # existential lower bound; raising to the allowed maximum only makes failure easier
            L += [f'(declare-const m{i} Real)',f'(assert (>= m{i} 0))']
            lower = f'(+ m{i} m{i})' if mode=='half' else f'm{i}'
            L += [f'(assert (<= {lower} x{i}{g}))' for g in goods]
    if mode=='weighted':
        # Input is a transitively closed subgraph of the natural order.
        assert all(i<j for i,j in E)
        for i,j in sorted(E):
            L += [f'(declare-const w{i}{j} Real)',f'(assert (>= w{i}{j} 0))']
            L += [f'(assert (<= w{i}{j} x{i}{g}))' for g in goods]
        for i,j,k in it.combinations(agents,3):
            if (i,j) in E and (j,k) in E:
                assert (i,k) in E
                L += [f'(assert (<= (+ w{i}{j} w{i}{k}) x{i}{g}))' for g in goods]
    def sumv(i,gs,extra=''):
        terms=[f'x{i}{g}' for g in gs] + ([extra] if extra else [])
        return '(+ '+' '.join(terms)+')' if len(terms)>1 else terms[0] if terms else '0'
    N=0
    for B in allocations():
        N+=1
        bad=set()
        for i,j in it.permutations(agents,2):
            own=sumv(i,B[i],'1')
            rival=B[j]
            if (i,j) in E and mode=='full':
                bad.add(f'(<= {own} {sumv(i,rival)})')
            elif len(rival)>1:
                bonus=(f'w{i}{j}' if mode=='weighted' else f'm{i}') if (i,j) in E else ''
                for g in rival:
                    rem=tuple(h for h in rival if h!=g)
                    bad.add(f'(<= {own} {sumv(i,rem,bonus)})')
        assert bad
        L += ['(assert (or '+' '.join(sorted(bad))+'))']
    assert N==1560
    code='\n'.join(L).encode()
    z=ct.CDLL('libz3.so.4')
    P,S,I=ct.c_void_p,ct.c_char_p,ct.c_int
    def call(name,ret,args,*vs):
        f=getattr(z,'Z3_'+name); f.restype=ret; f.argtypes=args
        return f(*vs)
    cfg=call('mk_config',P,[])
    call('set_param_value',None,[P,S,S],cfg,b'timeout',timeout.encode())
    call('set_param_value',None,[P,S,S],cfg,b'proof',b'true')
    ctx=call('mk_context',P,[P],cfg)
    print('Z3',call('get_full_version',S,[]).decode(),s,mode,N,len(code),'sort',r,file=sys.stderr,flush=True)
    solver=call('mk_solver',P,[P],ctx)
    call('solver_inc_ref',None,[P,P],ctx,solver)
    t=time.monotonic()
    call('solver_from_string',None,[P,P,S],ctx,solver,code)
    result=call('solver_check',I,[P,P],ctx,solver)
    print(s,mode,{-1:'unsat',0:'unknown',1:'sat'}[result],round(time.monotonic()-t,3),file=sys.stderr)
    if result!=-1: raise SystemExit('unsat proof unavailable')
    return ctx,solver,z
ctx,solver,L=solve(*sys.argv[1:])
import ctypes as C
p=C.c_void_p; s=C.c_char_p; zint=C.c_int
def bound(name, ar, ret):
    f=getattr(L,name); f.argtypes=ar; f.restype=ret; return f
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
  if ar==0 and k.startswith('m'):
   i=int(k[1:]);k='variable';a=[24+i]
  elif ar==0 and k.startswith('w'):
   i,j=map(int,k[1:]); k='variable'; a=[24+list(it.combinations(agents,2)).index((i,j))]
  elif ar==0 and k.startswith('x'):
   i,j=map(int,k[1:]);k='variable';a=[6*i+j]
  else:a=[encode(apparg(ctx,n,i)) for i in range(ar)]
 else:raise ValueError(('Unknown AST class',astkind(ctx,n)))
 idx=len(nodes)
 nodes.append((k,a));seen[n]=idx
 return idx
encode(dag)
assert len(nodes)>0
print(Counter(k for k,_ in nodes),file=sys.stderr,flush=True)
json.dump(nodes,sys.stdout,separators=(',',':'))
print()
