#!/usr/bin/env python3
"""Generate a compact Z3 trace for 9/6/2 lower-cone labels with overlap 2 or 3.
The rational replay regenerates all clauses independently.
"""
import sys
k=int(sys.argv[1]) if len(sys.argv)>1 else 3
if k not in (2,3):raise ValueError('overlap must be 2 or 3')

from itertools import product,permutations
# All bundle partitions via restricted-growth strings; exact nonnegative integer arithmetic.
def partition_walk(n=10,k=4):
    def walk(i,B):
        if i==n:
            if len(B)==k:yield tuple(tuple(X) for X in B)
            return
        for j in range(min(len(B)+1,k)):
            if j==len(B):
                B.append([i])
                if n-i-1>=k-len(B):yield from walk(i+1,B)
                B.pop()
            else:
                B[j].append(i)
                if n-i-1>=k-len(B):yield from walk(i+1,B)
                B[j].pop()
    return walk(0,[])


def eligible(P,X):
    A=0
    v=[sum(X[g] for g in B) for B in P]
    threshold=max(a-min(X[g] for g in B) for a,B in zip(v,P))
    for j,val in enumerate(v):
        if val>=threshold:A|=1<<j
    return A

def robust_cut_menu():
    X=[9,6,6,6,6,2,2,2,2,2]
    right=set(range(1,k+1))|set(range(5,9-k))
    Y=[9]+[6 if g in right else 2 for g in range(1,10)]
    E=[]
    for P in partition_walk():
        CX=[[h]+[m]*4+[1]*5 for h,m in ((3,2),(4,3),(5,3))]
        CY=[[h]+[m if g in right else 1 for g in range(1,10)]for h,m in ((3,2),(4,3),(5,3))]
        M=[eligible(P,row) for row in (X,Y)]
        for W in CX:M[0]&=eligible(P,W)
        for W in CY:M[1]&=eligible(P,W)
        if not M[0] or not M[1] or (M[0]|M[1]).bit_count()<3:continue
        J=[[] for _ in range(4)]
        for i in range(4):
          for j in range(4):
            if i==j:continue
            S=15^((1<<i)|(1<<j));a,b=M[0]&S,M[1]&S
            if a and b and (a|b).bit_count()==2:J[i].append(j)
        for i in range(4):
            if len(J[i])==3:E.append((i,P))
    return E


def all_support(E):
    data=[]
    trimF=set()
    for i,P in E:
       K=tuple(P[i])
       D=set(tuple(g for g in K if g!=h) for h in K)
       trimF|=D
       data.append((K,tuple(B for B in P if B!=K),D))
    # Finite singleton, pair, and triple trim universe plus the empty trim.
    if len(trimF)!={2:81,3:72}[k]:raise ValueError('incorrect trim census')
    A=[]
    for K,other,D in data:
       F={S for S in trimF if any(set(S)<=set(B) for B in other)}
       A.append((K,other,D,F))
    return A

import ctypes as ct

def solve(txt):
    z=ct.CDLL('libz3.so.4')
    P,S,I=ct.c_void_p,ct.c_char_p,ct.c_int
    def get(name,ret,types,*a):
        f=getattr(z,'Z3_'+name); f.restype=ret; f.argtypes=types;return f(*a)
    cfg=get('mk_config',P,[]);get('set_param_value',None,[P,S,S],cfg,b'timeout',b'300000')
    get('set_param_value',None,[P,S,S],cfg,b'proof',b'true')
    ctx=get('mk_context',P,[P],cfg)
    if k==3:
        logic=get('mk_string_symbol',P,[P,S],ctx,b'QF_LRA')
        s=get('mk_solver_for_logic',P,[P,P],ctx,logic)
    else:
        s=get('mk_solver',P,[P],ctx)
    get('solver_inc_ref',None,[P,P],ctx,s)
    get('solver_from_string',None,[P,P,S],ctx,s,txt)
    r=get('solver_check',I,[P,P],ctx,s)
    print('RESULT',r,len(txt),file=sys.stderr,flush=True)
    if r==1:
        a=get('solver_get_model',P,[P,P],ctx,s)
        print(get('model_to_string',S,[P,P],ctx,a).decode(),file=sys.stderr,flush=True)
    if r!=-1:raise SystemExit("No UNSAT proof.")
    return ctx,s,z
def model(A):
   # Cutter values and unrestricted real ranks of trim deletion.
   # Each plan either fails cutter EFX or requires a missing trim S
   # with rank smaller than every trim the plan can supply.
   L=['(set-logic QF_LRA)']
   for g in range(10):
      L += [f'(declare-const x{g} Real)',f'(assert (>= x{g} 1))']
   sortcuts=sorted(set(range(1,k))|set(range(k+1,4))|set(range(5,8-k))|set(range(9-k,9)))
   for i in sortcuts:L.append(f'(assert (>= x{i} x{i+1}))')
   if k==0:L.append('(assert (>= x1 x5))')
   def name(B):return 's'+''.join(map(str,B))
   for t in sorted(set().union(*(D for K,O,D,F in A))):
      L.append(f'(declare-const {name(t)} Real)')
   def val(S):
      x=[f'x{g}' for g in S]
      return '(+ '+' '.join(x)+')' if len(x)>1 else x[0] if x else '0'
   for _,(K,O,D,F) in enumerate(A):
      vk=val(K)
      Fail=[]
      for B in O:
         for g in B:
            S=tuple(x for x in B if x!=g)
            if S:Fail.append(f'(<= (+ {vk} 1) {val(S)})')
      # D intersect F implies a particular support can never trigger removal.
      q=[t for t in sorted(D) if t not in F]
      for d in q:
         Fail.append('(and '+' '.join(f'(< {name(d)} {name(t)})' for t in sorted(F))+')')
      L.append('(assert (or '+' '.join(Fail)+'))')
   return '\n'.join(L).encode()
A=all_support(robust_cut_menu())
trim_order=sorted(set().union(*(D for K,O,D,F in A)))
ctx,solver,L=solve(model(A))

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
  if ar==0 and k.startswith('s'):
   k0=tuple(int(g) for g in k[1:]);k='variable';a=[10+trim_order.index(k0)]
  elif ar==0 and k.startswith('x'):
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
