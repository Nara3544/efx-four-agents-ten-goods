# Python 3 + libz3.so.4; standard input OK. Exact local QF_LRA proof checks.
import ctypes as c, itertools as it
from collections import Counter
z=c.CDLL('libz3.so.4')
p=c.c_void_p;s=c.c_char_p
z.Z3_mk_config.restype=p
z.Z3_mk_context.argtypes=[p];z.Z3_mk_context.restype=p
z.Z3_eval_smtlib2_string.argtypes=[p,s];z.Z3_eval_smtlib2_string.restype=s
ctx=z.Z3_mk_context(z.Z3_mk_config())
def run(x):return z.Z3_eval_smtlib2_string(ctx,x.encode()).decode().strip()
def op(f,*a):return '('+f+' '+' '.join(map(str,a))+')'
def and_(*a):return op('and',*a) if a else 'true'
def or_(*a):return op('or',*a) if a else 'false'
def no(a):return op('not',a)
def ge(a,b):return op('>=',a,b)
def gt(a,b):return op('>',a,b)
def val(a,W):return op('+',*[f'w{a}_{g}' for g in sorted(W)]) if W else '0'
def trims(W):return [W-{g} for g in sorted(W)]
def cover(a,W,V):return and_(*(ge(val(a,W),val(a,d)) for d in trims(V)))
N=set(range(9));x={9};agents=set(range(4));G={0,1,2}
i,j,capped,D=0,1,2,3
def cap(a):return and_(*(ge(val(a,x),val(a,set(d))) for d in it.combinations(sorted(N),2)))
def above(a,W):return gt(val(a,W),val(a,x))
def fav(a,W,*args):return and_(*(ge(val(a,W),val(a,V)) for V in args))
def wc(a,W,*args):return and_(*(cover(a,W,V) for V in args))
def both(a,W,b,V,*vs):return and_(wc(a,W,V,*vs),wc(b,V,W,*vs))
def good(A,skip=None):
 assert set(A)==agents and set().union(*A.values())==N|x and sum(map(len,A.values()))==10
 assert all(A.values()) and any(A[a]==x for a in G)
 return and_(*(cover(a,A[a],A[b]) for a in A for b in A if a!=b and a!=skip))
def state(P,m,a,W,b,V,i=0):
 assert {i,m,a,b}==agents and m in G and W and V and P
 assert W|V|P<=N and len(W|V|P)==len(W)+len(V)+len(P)
 return and_(above(i,P),cover(m,x,P),both(a,W,b,V,P))
def better(P,T):return or_(gt(val(i,P),val(i,T)),ge(val(i,P),val(i,T)) if len(P)>len(T) else 'false')
def assert_(t):return op('assert',t)
print(run('(get-info :version)'))
print(run('(set-logic QF_LRA)\n'+''.join(f'(declare-const w{a}_{g} Real)(assert (>= w{a}_{g} 0))\n' for a in agents for g in range(10))+''.join(assert_(cap(a)) for a in G)))
cnt=Counter(); feasible=Counter()
def check(name,facts,goal):
 r=run('(push 1)'+assert_(and_(*facts))+'(check-sat)(push 1)'+assert_(no(goal))+'(check-sat)').splitlines()
 if r not in (['sat','unsat'],['unsat','unsat']):
  print(name,r);print(run('(get-model)'));raise AssertionError(name)
 assert not run('(pop 2)')
 cnt[name]+=1;feasible[name]+=int(r[0]=='sat')
def forb(a,F,T,U):
 return and_(no(cover(a,T,F)),no(cover(a,U,F)))
def trial(name,H,A,t):
 check(name+' other',H,good(A,skip=t))
 check(name+' failure',H+[no(good(A))],forb(t,F,T,U))
def cont(name,H):
 check(name,H,and_(gt(val(i,U),val(i,T)),cover(i,T,U),wc(j,x,T,U),wc(capped,x,T,U)))
# Initialization. i,j,capped are A,C,B. For the generic offending
# owner a and two remaining rows b,d, let Y be the complained-of set.
A,C,B=0,1,2
for ny in range(4,8):
 Y=set(range(ny))
 for nw in range(1,9-ny):
  W=set(range(ny,ny+nw));V=N-Y-W
  for nt in range(3,ny):
   T=set(range(nt))
   H=[both(B,W,D,V,Y),no(cover(C,x,Y)),cover(C,x,T),cover(A,x,T)]
   for t,m in [(A,C),(C,A)]:
    check('1 cap complains',H+[above(t,T)],state(T,m,B,W,D,V,t))
   H=[both(A,W,B,V,Y),above(C,T),cover(C,x,T)]
   check('1 outsider floor',H,and_(fav(A,W,T),fav(B,V,T)))
# After the extension only its utility floors and mutual EFX are used:
for nt in range(3,7):
 T=set(range(nt))
 for na in range(1,9-nt):
  WA=set(range(nt,nt+na));WB=N-T-WA
  H=[above(C,T),cover(C,x,T),both(A,WA,B,WB),fav(A,WA,T),fav(B,WB,T)]
  check('1 D accepts',H+[wc(D,T,WA,WB)],and_(both(A,WA,B,WB,T),wc(D,T,WA,WB),cover(C,x,T)))
  U=WA-{min(WA)}
  H+=[gt(val(D,U),val(D,T)),wc(D,U,WA,WB)]
  if not U:
   check('1 nonempty',H,'false');continue
  check('1 D rejects',H,and_(both(D,U,B,WB),fav(D,U,T),fav(B,WB,T)))
  for ntp in range(3,nt+1):
   Tp=set(range(ntp))
   for t,m in [(A,C),(C,A)]:
    check('1 nested',H+[above(t,Tp),cover(m,x,Tp)],state(Tp,m,D,U,B,WB,t))
for nt,ny in [(3,4),(3,5),(4,4)]:
 T=set(range(nt));Y=set(range(nt,nt+ny));Z=N-T-Y
 for B,C in [(capped,D),(D,capped)]:
  base=[above(i,T),cover(j,x,T),both(B,Y,C,Z,T),or_(no(cover(i,T,Y)),no(cover(j,x,Y)))]
  for nu in range(3,ny):
   U=set(sorted(Y)[:nu]);F=N-T-U
   H=base+[or_(gt(val(i,U),val(i,T)),above(j,U),above(B,U) if B==capped and nt==3 else 'false'),cover(i,T,U),cover(j,x,U)]
   if B==capped:
    if nt==3:
     H+=[cover(B,x,U)]
     for who,other in [(j,B),(B,j)]:
      check('2a3',H+[above(who,U)],good({i:T,who:U,other:x,C:F}))
     H+=[no(above(j,U)),no(above(B,U))]
    else:
     V=T-{min(T)}
     for a,d in [(i,j),(j,i)]:
      check('2a4 bonus',H+[above(B,V),gt(val(a,U),val(a,T if a==i else x))],good({a:U,d:x,B:V,C:N-U-V}))
     H+=[cover(B,x,T)]
     check('2a4 j',H+[above(j,U)],good({i:T,j:U,B:x,C:F}))
     H+=[no(above(j,U))]
    cont('2a setup',H)
    for R,P in [(T,U),(U,T)]:
     for who,other in [(j,B),(B,j)]:
      trial('2a cap',H+[fav(who,R,P)],{i:P,who:R,other:x,C:F},who)
     trial('2a D',H+[forb(j,F,T,U),fav(C,R,P)],{i:P,j:F,B:x,C:R},C)
   else:
    check('2b C',H,and_(wc(C,x,T,U),wc(C,Z,T,U)))
    H1=H+[above(j,U)]
    if nt==4:
     V=T-{min(T)};Fp=N-U-V
     for a in G:
      A={i:V,j:U,C:Fp};A[D]=A[a];A[a]=x
      check('2b triples',H1+[above(i,V),fav(D,A[D],V,U,Fp)],good(A))
    else:check('2b T small',H1,cover(i,x,T))
    H1+=[cover(i,x,T)]
    check('2b D F',H1+[fav(D,F,T,U)],good({D:F,i:T,j:U,C:x}))
    check('2b D U',H1+[fav(D,U,T,F)],good({D:U,i:T,j:x,C:F}))
    check('2b D T ix',H1+[fav(D,T,U,F),cover(i,x,U)],good({D:T,i:x,j:U,C:F}))
    check('2b D T jx',H1+[fav(D,T,U,F),no(cover(i,x,U))],good({D:T,i:U,j:x,C:F}))
    H+=[no(above(j,U))]
    cont('2b setup',H)
    for R,P in [(T,U),(U,T)]:
     trial('2b D',H+[fav(D,R,P)],{i:P,D:R,j:x,C:F},D)
     for who,other in [(j,C),(C,j)]:
      trial('2b cap',H+[forb(D,F,T,U),fav(who,R,P)],{i:P,D:F,who:R,other:x},who)
for nt,nu in [(3,3),(3,4),(4,3)]:
 T=set(range(nt));U=set(range(nt,nt+nu));F=N-T-U
 base=[above(i,T),gt(val(i,U),val(i,T)),wc(j,x,T,U),wc(capped,x,T,U)]+[forb(a,F,T,U) for a in agents-{i}]
 e=min(F);S=T|{e};Q=F-{e}
 def fails(a):return and_(*(no(wc(a,F-{g},T|{g},U)) for g in F))
 for k,l,m in [(D,j,capped),(j,D,capped)]:
  H=base+[wc(k,Q,S,U)]
  if k==D:
   H+=[or_(above(l,S),no(above(m,S)))]
   check('3 kD',H,or_(cover(m,x,S),gt(val(l,S),val(l,x))))
  else:
   H+=[fails(D)]
   check('3 lD',H,gt(val(D,S),val(D,U)))
  if k==D:
   check('3 simple kD',H+[no(cover(m,x,S))],and_(gt(val(l,S),val(l,U)),cover(l,S,Q)))
  else:
   check('3 simple lD',H,and_(gt(val(l,S),val(l,U)),gt(val(l,S),val(l,Q))))
  for R,P in [(S,U),(U,S)]:
   for first in [True,False]:
    if first:
     A=H+[fav(l,R,P),cover(l,R,Q)];who=l;other=k;V=Q
    else:
     if len(Q)==1:
      check('3 singleton',H,cover(l,R,Q));continue
     V={min(Q)};who=k;other=l
     A=H+[gt(val(l,V),val(l,S)),gt(val(l,V),val(l,U)),fav(k,R,P)]
    check(f'3 simple {first}',A,and_(state(P,m,who,R,other,V),better(P,T)))
    check(f'3 mutual {first}',A,both(who,R,other,V,P))
    check(f'3 immediate {first}',A+[cover(m,x,P)],and_(state(P,m,who,R,other,V),better(P,T)))
    A+=[no(cover(m,x,P))]
    if who==D or P!=S:
     check(f'3 impossible {first}',A,'false')
    else:
     check(f'3 rotate {first}',A,and_(state(U,who,m,S,other,V),better(U,T)))
 for k in agents-{i}:
  H=base+[fails(k),fav(k,Q,*trims(F))]
  check('3 cut',H,and_(gt(val(k,Q),val(k,U)),gt(val(k,S),val(k,U)),wc(k,Q,U),wc(k,S,U)))
print('name: checks / feasible antecedents')
for key in cnt:print(key,cnt[key],feasible[key])
print('total',sum(cnt.values()),sum(feasible.values()))
