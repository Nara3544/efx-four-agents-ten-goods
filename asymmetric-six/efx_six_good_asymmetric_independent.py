from itertools import combinations as C,permutations as P
from ctypes import *
from os import environ
D=CDLL('libz3.so.4')
def sym(name,typs,ret):
  f=getattr(D,name); f.argtypes=typs; f.restype=ret; return f
p=c_void_p; t=c_char_p
cfg=sym('Z3_mk_config',[],p)()

sym('Z3_set_param_value',[p,t,t],None)(cfg,b'timeout',b'240000')
ctx=sym('Z3_mk_context',[p],p)(cfg)
slv=sym('Z3_mk_solver',[p],p)(ctx)
sym('Z3_solver_inc_ref',[p,p],None)(ctx,slv)
labels=tuple(range(6)); agents=tuple(range(4)); A=3;B=2
s=[];count={}
def form(i,L,R):
   terms=[]
   for g in sorted(set(L)|set(R)):
     if (g in L)==(g in R):continue
     name=f'a{i}_{g}'
     terms.append(name if g in L else f'(- {name})')
   return '0' if not terms else terms[0] if len(terms)==1 else f"(+ {' '.join(terms)})"
for i in agents:
  for g in labels:
    s+=['(declare-fun a%d_%d () Real)'%(i,g),'(assert (> a%d_%d 0))'%(i,g)]
for i in agents:
 s+=['(assert (= (+ '+' '.join(f'a{i}_{g}' for g in labels)+') 1))']
for u,v in zip(labels,labels[1:]):
 s+=[f'(assert (<= a{B}_{u} a{B}_{v}))']
for k in (1,2):
 for I in C(labels,k+1):
  rem=tuple(g for g in labels if g not in I)
  splits = [(frozenset([u]),frozenset([v]),frozenset([w])) for u,v,w in [rem]] if k==2 else [(frozenset([g]),frozenset([h]),frozenset(u for u in rem if u not in [g,h])) for g,h in C(rem,2) if I<tuple(u for u in rem if u not in [g,h])]
  for J,K,L in splits:
   for assignment in P([frozenset(I),J,K,L]):
    count[k]=count.get(k,0)+1
    q=[f'(> {form(B,assignment[A],assignment[B])} 0)']
    for j,block in enumerate(assignment):
      if len(block)==1:continue
      for i,own in enumerate(assignment):
       if j!=i:
        for g in block:q.append(f'(> {form(i,block-{g},own)} 0)')
    s+=['(assert (or '+' '.join(q)+'))']
assert count=={1:1080,2:480},count
sym('Z3_solver_from_string',[p,p,t],None)(ctx,slv,'\n'.join(s).encode())
print('independent asymmetric encoding:',count,flush=True)
status=sym('Z3_solver_check',[p,p],c_int)(ctx,slv)
print('result',status,flush=True)
