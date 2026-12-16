import ctypes as C, itertools as J, os
from collections import Counter
from time import perf_counter
L=C.CDLL('libz3.so.4')
P=C.c_void_p; S=C.c_char_p; I=C.c_int
def api(n,r,*a):
    f=getattr(L,n)
    f.restype=r
    f.argtypes=a
    return f
c=api('Z3_mk_config',P)()
ctx=api('Z3_mk_context',P,P)(c)
logic=api('Z3_mk_string_symbol',P,P,S)(ctx,b'QF_LRA')
solver=api('Z3_mk_solver_for_logic',P,P,P)(ctx,logic)
api('Z3_solver_inc_ref',None,P,P)(ctx,solver)
rows=[['g_%d_%d'%(i,k) for k in range(6)] for i in range(4)]
def value(i,b):
    q=[rows[i][k] for k in b]
    return q[0] if len(q)==1 else '(+ '+' '.join(q)+')' if q else '0'
lines=['(set-logic QF_LRA)']
for row in rows:
    lines.extend('(declare-const %s Real)'%x for x in row)
    lines.extend('(assert (> %s 0))'%x for x in row)
    if os.environ.get('NORMALIZE','0') == '1':
        lines.append('(assert (= (+ %s) 1))'%' '.join(row))
G=set(range(6))
def partitions():
    for k in range(1,4):
        for A in J.combinations(range(6),k):
            U=G-set(A)
            for l in range(1,min(3,len(U)-2)+1):
                for B in J.combinations(sorted(U),l):
                    V=U-set(B)
                    for q in range(1,min(3,len(V)-1)+1):
                        for C_ in J.combinations(sorted(V),q):
                            yield A,B,C_,tuple(sorted(V-set(C_)))
if os.environ.get('ORDER_B','0')=='1':
    for a,b in zip(rows[1],rows[1][1:]): lines.append('(assert (<= %s %s))'%(a,b))
counts=Counter()
allp=set()
mode=os.environ.get('MODE','original')
pat=os.environ.get('PAT','single')
extra={'single':(), 'doubleout':((1,2),), 'doublein':((2,0),), 'disjoint':((2,3),), 'chain':((0,2),), 'mutual':((0,1),)}[pat]
for Q in partitions():
    counts[tuple(sorted(map(len,Q)))]+=1
    allp.add(Q)
    # Use "not (and ...)" witness clauses, retaining singleton-to-empty
    # comparisons, taking every deletion, and impose NO ordering on a row.
    witnesses=[]
    for i,j in J.permutations(range(4),2):
        for T in J.combinations(Q[j],len(Q[j])-1):
            witnesses.append('(>= %s %s)'%(value(i,Q[i]),value(i,T)))
    if mode=='original':
        for i,j in ((1,0),)+extra:
            witnesses.append('(>= %s %s)'%(value(i,Q[i]),value(i,Q[j])))
    elif mode=='nosign':
        pass
    elif mode=='reverse_lit':
        witnesses.append('(< %s %s)'%(value(1,Q[1]),value(1,Q[0])))
    else:
        raise ValueError(mode)
    lines.append('(assert (not (and %s)))'%' '.join(witnesses))
assert len(allp)==1560
assert counts=={(1,1,1,3):480,(1,1,2,2):1080}
print('partition counts',counts, 'unique', len(allp), 'SMT bytes',sum(map(len,lines)), 'mode',mode, 'pattern',pat,flush=True)
start=perf_counter()
api('Z3_solver_from_string',None,P,P,S)(ctx,solver,'\n'.join(lines).encode())
res=api('Z3_solver_check',I,P,P)(ctx,solver)
print('check',res,'seconds',round(perf_counter()-start,3),flush=True)
if res==0:
    print(api('Z3_solver_get_reason_unknown',S,P,P)(ctx,solver).decode())
if res==1:
    m=api('Z3_solver_get_model',P,P,P)(ctx,solver)
    print(api('Z3_model_to_string',S,P,P)(ctx,m).decode())
