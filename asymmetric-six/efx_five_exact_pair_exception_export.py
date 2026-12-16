#!/usr/bin/env python3
"""Export an untrusted Z3 proof for size-five reserve repair with exceptional labels.
Usage: python3 efx_five_exact_pair_exception_export.py D > proof.json
For proof soundness run the independent rational replay.
"""
import itertools as it
import sys
D=int(sys.argv[1]) if len(sys.argv)>1 else 1
if D not in (1,2):raise ValueError('only D=1 and D=2 are established')
K=5-D
LABELS=5+D
ROW=LABELS+1

def dispositions():
    # Enumerate positions of offered subset, assign residual owners, distribute
    # five identical copies by an integer composition (not raw allocation words).
    for n in range(6):
        for O in it.combinations(range(5),n):
            R=tuple(x for x in range(5)if x not in O)
            for own in it.product(range(3),repeat=len(R)):
                B=tuple(tuple(x for x,j in zip(R,own)if j==i)for i in range(3))+(O,)
                if n==0 and all(1<=len(b)<=2 for b in B[:3]):
                    yield B[:3]+(B[-1]+tuple(range(5,LABELS)),),(0,0,0,K)
                if n in (1,2) and all(B[:3]):
                    yield B[:3]+(B[-1]+tuple(range(5,LABELS)),),(0,0,0,K)
                if O==(0,1):
                    for a in range(K+1):
                      for b in range(K+1-a):
                        for c in range(K+1-a-b):
                          q=(a,b,c,K-a-b-c)
                          if q[3]:continue
                          for W in it.product(range(3),repeat=D):
                            P=tuple(S+tuple(5+g for g,j in enumerate(W)if j==i)for i,S in enumerate(B))
                            if all(len(S)+r>0 for S,r in zip(P,q)):yield P,q

def produce():
    A=['(set-logic QF_LRA)']
    for j in range(3*ROW): A.extend([f'(declare-const x{j} Real)',f'(assert (>= x{j} 1))'])
    def value(i,S,c):
       t=[f'x{ROW*i+j}'for j in S]
       if c:t.append(f'(* {c} x{ROW*i+LABELS})')
       return '(+ '+' '.join(t)+')'if len(t)>1 else t[0] if t else '0'
    def tests(B,C):
        for i in range(3):
            own=value(i,B[i],C[i])
            for j,(S,c) in enumerate(zip(B,C)):
                if j==i:continue
                for g in S:
                    yield f'(>= {own} {value(i,tuple(h for h in S if h!=g),c)})'
                if c:yield f'(>= {own} {value(i,S,c-1)})'
    A.extend('(assert '+q+')'for q in tests(((0,1,2),(3,),(4,),tuple(range(5,LABELS))),(0,0,0,K)))
    for B,C in dispositions():
        A.append('(assert (not (and '+' '.join(tests(B,C))+')))')
    return '\n'.join(A).encode()

import ctypes as ct

def solve(txt):
    z=ct.CDLL('libz3.so.4')
    P,S,I=ct.c_void_p,ct.c_char_p,ct.c_int
    def get(name,ret,types,*a):
        f=getattr(z,'Z3_'+name); f.restype=ret; f.argtypes=types;return f(*a)
    cfg=get('mk_config',P,[]);get('set_param_value',None,[P,S,S],cfg,b'timeout',b'180000')
    get('set_param_value',None,[P,S,S],cfg,b'proof',b'true')
    ctx=get('mk_context',P,[P],cfg)
    logic=get('mk_string_symbol',P,[P,S],ctx,b'QF_LRA')
    s=get('mk_solver_for_logic',P,[P,P],ctx,logic)
    get('solver_inc_ref',None,[P,P],ctx,s)
    get('solver_from_string',None,[P,P,S],ctx,s,txt)
    r=get('solver_check',I,[P,P],ctx,s)
    print('RESULT',r,len(txt),file=sys.stderr,flush=True)
    if r==1:
        a=get('solver_get_model',P,[P,P],ctx,s)
        print(get('model_to_string',S,[P,P],ctx,a).decode(),file=sys.stderr,flush=True)
    if r!=-1:raise SystemExit("No UNSAT proof.")
    return ctx,s,z

ctx,solver,L=solve(produce())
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
  if ar==0 and k.startswith('x'):
   i=int(k[1:]);k='variable';a=[i]
  else:a=[encode(apparg(ctx,n,i)) for i in range(ar)]
 else:raise ValueError(('Unknown AST class',astkind(ctx,n)))
 idx=len(nodes)
 nodes.append((k,a));seen[n]=idx
 return idx
encode(dag)
assert len(nodes)>0
print(__import__('collections').Counter(k for k,_ in nodes),file=sys.stderr,flush=True)
json.dump(nodes,sys.stdout,separators=(',',':'))
print()
