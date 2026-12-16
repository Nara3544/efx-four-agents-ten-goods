#!/usr/bin/env python3
"""Adversarial local checks for the two-capped-row proof.
Python 3, libz3.so.4; assertions enabled. No network or search over discretized profiles.
All allocations are checked against all individual deletions, including zero goods.
"""
import ctypes as c
from collections import Counter
from itertools import combinations, permutations
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
z = c.CDLL('libz3.so.4')
p, s = c.c_void_p, c.c_char_p

def api(name, result, *args):
    f = getattr(z,"Z3_"+name)
    f.restype, f.argtypes = result, args
    return f

cfg = api("mk_config",p)()
ctx = api("mk_context",p,p)(cfg)
api("del_config",None,p)(cfg)
evaluate = api("eval_smtlib2_string",s,p,s)

def run(cmd):
    return evaluate(ctx,cmd.encode()).decode().strip()

A,B,C,D = agents = 'ABCD'
N = 'abcdefghi'
x = 'x'
M = N+x
one = '1'

def op(symbol,*args):
    return '('+symbol+' '+' '.join(args)+')'

def all_(*fs): return op('and',*fs) if fs else 'true'
def any_(*fs): return op('or',*fs) if fs else 'false'
def no(f): return op('not',f)
def gt(u,v): return op('>',u,v)
def ge(u,v): return op('>=',u,v)
def eq(u,v): return op('=',u,v)
def add(u,v): return op('+',u,v)

@lru_cache(None)
def val(i,H):
    assert len(set(H))==len(H)
    if not H:return '0'
    if len(H)==1:return i+H
    return op('+',*(i+g for g in H))

def trims(H):
    return [H.replace(g,'') for g in H]

def subsets(H,n):
    return [''.join(t) for t in combinations(H,n)]

def fav(i,S,*others):
    return all_(*(ge(val(i,S),val(i,T)) for T in others))

def cov(i,S,*others):
    return fav(i,S,*(T for H in others for T in trims(H)))

def both(i,S,j,T,*others):
    return all_(cov(i,S,T,*others),cov(j,T,S,*others))

def beats(i,S,*others):
    return all_(*(gt(val(i,S),val(i,T)) for T in others))

def big_trim(i,H,*others):
    return any_(*(beats(i,T,*others) for T in trims(H)))

def chosen(i,H,T):
    assert T in trims(H)
    return fav(i,T,*trims(H))

def allocation(*blocks):
    assert len(blocks)==4 and all(blocks) and sorted(''.join(blocks))==sorted(M)
    tests = [ge(val(i,S),val(i,T)) for i,S in zip(agents,blocks)
             for j,R in zip(agents,blocks) if j!=i for T in trims(R)]
    assert len(tests)==30
    return all_(*tests)

vs = [i+g for i in agents for g in M]
init = ['(set-logic QF_LRA)']
for var in vs:
    init += ['(declare-const '+var+' Real)','(assert '+ge(var,'0')+')']
for i in A+B:
    init += ['(assert '+eq(val(i,x),one)+')',
             '(assert '+fav(i,x,*subsets(N,2))+')']
assert not run('\n'.join(init))
total,real = Counter(),Counter()

def check(tag,hyp,claim):
    total[tag]+=1
    start = '(push) (assert '+all_(*hyp)+') (check-sat)'
    head = run(start)
    assert head in ('sat','unsat'),head
    real[tag]+=(head=='sat')
    result = run('(assert '+no(claim)+') (check-sat)')
    if result!='unsat':
        print('Failure:',tag,total[tag],result)
        print(run('(get-value ('+' '.join(vs)+'))'))
        raise AssertionError(tag)
    assert not run('(pop)')

def finish():
    for key in total: print(key, total[key],real[key])
    print("total",sum(total.values()),sum(real.values()))
    api("del_context",None,p)(ctx)

# Section 1. All nonempty ordered block sizes for the three-row oracle,
# up to relabeling residual goods. Rename A,B so A attains the envelope on S
# for the low branch; on T for the high branch.
def env(H):
    a,b = val(A,H),val(B,H)
    return op('ite',ge(a,b),a,b)

def state(T,Y,Z):
    return all_(gt(val(A,T),one),cov(B,x,T),both(C,Y,D,Z,T))

def dist(S,R,F):
    assert len(S)>=3 and len(R)>=3 and len(S)+len(R)<=7
    assert sorted(S+R+F)==sorted(N)
    req = [gt(val(A,S),one),gt(val(B,R),one),cov(D,F,S,R)]
    if len(S)+len(R)==7:req += [cov(B,x,S,R), cov(A,S,R)]
    return req

for n in range(1,8):
    for m in range(1,9-n):
        S,Y,Z = N[:n],N[n:n+m],N[n+m:]
        oracle = [both(C,Y,D,Z,S)]
        oracle += [ge(env(S),env(W)) for W in trims(Y)+trims(Z)]
        check('1.low',oracle+[ge(one,env(S)),eq(env(S),val(A,S))],
              allocation(S,x,Y,Z))
        for t in range(3,n+1):
            T = S[:t]
            check('1.high',oracle+[gt(val(A,T),one),cov(A,x,T),cov(B,x,T)],
                  state(T,Y,Z))

# States under completed witnesses. Objector can be either row; choose U by
# minimality among all offending nonempty subsets of Y. Checked size support
# includes every ordered state shape, also those forced impossible by caps.
for t in range(1,8):
    for y in range(1,9-t):
        T,Y,Z=N[:t],N[t:t+y],N[t+y:]
        situ=[state(T,Y,Z),no(allocation(T,x,Y,Z))]
        objection=any_(no(cov(A,T,Y)),no(cov(B,x,Y)))
        check('1.objection',situ,any_(objection,no(cov(A,T,Z)),no(cov(B,x,Z))))
        if (t,y,len(Z)) not in [(3,4,2),(3,5,1),(4,4,1)]:
            check('1.sizes',situ+[objection],'false')
            continue
        for u in range(1,y):
            U=Y[:u]
            F=Y[u:]+Z
            h=situ+[objection,any_(gt(val(A,U),val(A,T)),gt(val(B,U),one)),
                    cov(A,T,U),cov(B,x,U)]
            if u<3:check('1.min-size',h,'false');continue
            check('1.distinct',h+[gt(val(B,U),one)],all_(*dist(T,U,F)))
            check('1.same',h+[ge(one,val(B,U))],
                  all_(gt(val(A,U),val(A,T)),cov(A,T,U),cov(B,x,T,U),
                       cov(D,F,T), fav(D,F,U)))
# Section 2. The first two trials. D's witness precedes the first choice.
# Renaming C,D after a failure is valid because C with F then covers S,R in full.
def trials(S,R,F,assumptions):
    for chosen_set in (S,R):
        cases = [(chosen_set==R, [], S,x)]
        if chosen_set==S:
            cases = [(True,[cov(A,x,R)],x,R),(True,[no(cov(A,x,R))],R,x)]
        for used,extra,a,b in cases:
            if not used:continue
            h=assumptions+extra+[fav(C,chosen_set,S,R)]
            check('2.first',h+[no(allocation(a,b,chosen_set,F))],
                  all_(big_trim(C,F,S,R),fav(C,F,S,R)))
            # Reversed trial, using the first obstruction, not a second witness.
            h=assumptions+extra+[big_trim(C,F,S,R),fav(D,chosen_set,S,R)]
            check('2.reverse',h+[no(allocation(a,b,F,chosen_set))],
                  big_trim(D,F,S,R))
            if len(F)==2:
                g,f=F
                h=assumptions+extra+[fav(D,chosen_set,S,R)]
                for k in C+D:
                    h+=[fav(k,g,S,R)]+[no(fav(k,u,S,R)) for u in (x,f)]
                check('2a.common',h,allocation(a+f if a==x else a,
                                               b+f if b==x else b,g,chosen_set))

for n in (3,4):
    S,R,F=N[:n],N[n:7],N[7:]
    base=dist(S,R,F)
    for T in trims(S):
        if len(T)==3:
            check('2a.shrink',base+[gt(val(A,T),one)],
                  all_(*dist(T,R,F+next(g for g in S if g not in T))))
    h=base+[cov(A,x,S)]
    trials(S,R,F,h)
    H=x+F
    for k in C+D:
        check('2a.mark',h+[big_trim(k,F,S,R)],any_(*(fav(k,g,S,R) for g in F)))
    for g,f in permutations(H,2):
        check('2a.extend-ready',h+[fav(C,g,S,R),fav(D,f,S,R)],both(C,g,D,f,S,R))
    # Whatever the two-agent extension returns, it partitions H by size 1+2.
    for n1 in [1,2]:
        for H1 in subsets(H,n1):
            H2=''.join(g for g in H if g not in H1)
            check('2a.extend',h+[both(C,H1,D,H2),fav(C,H1,S,R),fav(D,H2,S,R)],
                  allocation(S,R,H1,H2))

# Two triples. T,U,F denote the pre-optimization partition.
T,U,F=N[:3],N[3:6],N[6:]
h=dist(T,U,F)
trials(T,U,F,h)
h=h+[big_trim(k,F,T,U) for k in C+D]
H=x+F
check('2b.x',h+[cov(C,x,F)],allocation(T,U,x,F))
h=h+[no(cov(k,x,F)) for k in C+D]
for g in F:
    P=F.replace(g,'')
    # Up to swapping the identities of the capped rows and their triples.
    check('2b.small',h+[fav(C,T,U,*H),chosen(D,F,P)],allocation(x+g,U,T,P))
for g,f in permutations(H,2):
    extra=[a for a in H if a not in [g,f]]
    for e,d in permutations(extra):
        check('2b.distinct',h+[fav(C,g,*H),fav(D,f,*H),beats(C,g,T,U),beats(D,f,T,U)],allocation(T,U,g+e,f+d))
for r in H:
    hh=h+[all_(beats(k,r,T,U),fav(k,r,*H)) for k in C+D]
    for P in subsets(H.replace(r,''),2):
        oth=''.join(g for g in H if g not in P)
        check('2b.pair',hh+[fav(C,P,r)],allocation(T,U,P,oth))
    check('2b.global-high',hh,all_(*(fav(k,r,*M) for k in C+D)))
    if r==x:
        check('2b.h=x',hh,any_(*(fav(C,P,x) for P in subsets(F,2))))
# Section 2b, constrained maximum and escape. Rename the optimizing triples as S,R;
# h remains a highest singleton over the entire ground set for both outsiders.
S,R=N[:3],N[3:6]
high,p0,q0=N[6:]
extra=x+p0+q0
base=[gt(val(A,S),one),gt(val(B,R),one)]+[fav(k,high,*M,S,R) for k in C+D]
for P in subsets(extra,2):
    oth=high+next(u for u in extra if u not in P)
    check('2b.new-pair',base+[fav(C,P,high)],allocation(S,R,P,oth))
base+=[beats(k,high,*subsets(extra,2)) for k in C+D]
# A one-spare triple on S over h for C, using t as the dearer of t,u to D.
# R and outsider/label swaps give the identical implication.
t,u,r=S
V=t+u+p0
bad=base+[beats(C,V,high),fav(D,t,u)]
trial=allocation(x+r,R,V,high+q0)
check('2b.escape-first',bad+[no(trial)],beats(D,t+p0,high+q0))
check('2b.escape-swap',bad+[no(trial),beats(D,t+p0,high+r)],
      allocation(x+u,R,high+q0+r,t+p0))
check('2b.escape-pad',bad+[no(trial),fav(D,high+r,t+p0)],
      allocation(x+q0,R,V,high+r))

singles_S=set(trims(S+p0)+trims(S+q0))
singles_R=set(trims(R+p0)+trims(R+q0))
base += [fav(k,high,*sorted(singles_S|singles_R)) for k in C+D]
opt = add(val(A,S),val(B,R))
# Every disjoint one-spare reorientation must obey this comparison if
# both new triples clear the capped agents' thresholds.
def local_max(a,b):
    assert not set(a)&set(b)
    return op('=>',all_(beats(A,a,x),beats(B,b,x)),ge(opt,add(val(A,a),val(B,b))))
single = [local_max(a,R) for a in sorted(singles_S)]
single += [local_max(S,b) for b in sorted(singles_R)]
check('2b.replace',base+single,all_(cov(A,S,S+p0,S+q0),cov(B,R,R+p0,R+q0)))
base += [cov(A,S,S+p0,S+q0),cov(B,R,R+p0,R+q0)]
P=extra
for c,a,b in [(S,P,R),(R,S,P),(P,S,R)]:
    check('2b.ordinary',base+[cov(A,S,P),cov(B,R,P),fav(C,c,S,R,P)],
          allocation(a,b,c,high))

weakB=base+[no(cov(B,R,P)),fav(B,q0,p0)]
check('2b.weak',weakB,beats(B,x+q0,R))
menu1=weakB+[cov(A,S,R+p0)]
for c,a,b,extra0 in [(x+q0,S,R+p0,[]),(R+p0,S,x+q0,[]),
                     (S,x+q0,R+p0,[cov(A,x+q0,R+p0)]),
                     (S,R+p0,x+q0,[no(cov(A,x+q0,R+p0))])]:
    check('2b.menu1',menu1+extra0+[fav(C,c,S,R+p0,x+q0)],
          allocation(a,b,c,high))

menu2=weakB+[no(cov(A,S,R+p0)),cov(A,S,P)]
check('2b.nonstrong',menu2,beats(A,R,S))
menu2 += [local_max(R,b) for b in trims(S+p0)]
check('2b.reversal',menu2,cov(B,R,S+p0))
for c,a,b in [(x+q0,S+p0,R),(S+p0,R,x+q0),(R,S+p0,x+q0)]:
    check('2b.menu2',menu2+[fav(C,c,S+p0,R,x+q0)],allocation(a,b,c,high))

# Two weak rows. B's cheaper spare is p0; loop over A's cheaper spare.
cross=[local_max(a,b) for a in sorted(singles_R) for b in sorted(singles_S)
       if not set(a)&set(b)]
for cheap,expensive in [(p0,q0),(q0,p0)]:
    H=weakB+[no(cov(A,S,P)),fav(A,expensive,cheap),no(cov(A,S,R+p0)),
             no(cov(B,R,S+cheap))]
    check('2b.simultaneous',H+cross,'false')
    # Explicitly verify every simultaneous disjoint replacement, including
    # replacing the common cheaper spare when both improvements use it.
    for a,b in [(a,b) for a in trims(R+p0) for b in trims(S+cheap)]:
        aa=a if not set(a)&set(b) else a.replace(p0,q0)
        assert not set(aa)&set(b) and aa in singles_R and b in singles_S
        check('2b.exchange',H+[beats(A,a,S),beats(B,b,R)],
              all_(beats(A,aa,S,x),beats(B,b,R,x),
                   *(fav(k,high,aa,b) for k in C+D),
                   gt(add(val(A,aa),val(B,b)),opt)))
# Section 3. Same-claimant maximum. T,U are ordered and may have unequal sizes.
for t,u in [(3,3),(3,4),(4,3)]:
    T,U,F=N[:t],N[t:t+u],N[t+u:]
    base=[beats(A,U,T),beats(A,T,x),cov(A,T,U),cov(B,x,U,T),cov(D,F,T,U)]
    for c,a in [(T,U),(U,T)]:
        check('3.first',base+[fav(C,c,T,U),no(allocation(a,x,c,F))],
              all_(big_trim(C,F,T,U),fav(C,F,T,U)))
        check('3.reverse',base+[fav(D,c,T,U),big_trim(C,F,T,U),
                                no(allocation(a,x,F,c))],
              big_trim(D,F,T,U))
    base += [big_trim(k,F,T,U) for k in C+D]
    for e in F:
        L=T+e
        Q=F.replace(e,'')
        # The Case I outsider is named D, the other C; the original witness
        # identity no longer matters after (1) is obtained.
        neutral=base[:4]+base[5:]+[gt(val(A,e),'0')]
        case1=neutral+[cov(D,Q,L,U)]
        for R,P in [(L,U),(U,L)]:
            for branch in [1,2]:
                if branch==1:
                    H=case1+[fav(C,R,L,U),cov(C,R,Q)]
                    c,d=R,Q
                    small=D
                    little=Q
                else:
                    if len(Q)==1:
                        check('3.singleton',case1+[fav(C,R,L,U)],cov(C,R,Q))
                        continue
                    # Name the more valuable element of Q first (symmetry).
                    q=Q[0]
                    H=case1+[fav(C,q,*Q),beats(C,q,L,U),fav(D,R,L,U)]
                    c,d=q,R
                    small=C
                    little=q
                assert sorted(P+c+d)==sorted(N) or (
                    len(P+c+d)==8 and len(set(P+c+d))==8)
                check('3.outsiders',H,
                      all_(both(C,c,D,d,P),cov(small,little,L,U),beats(A,P,T)))
                check('3.better',H+[cov(B,x,P)],all_(state(P,c,d),beats(A,P,T)))
                if P==U:
                    check('3.not-U',H+[no(cov(B,x,P))],'false')
                    continue
                HH=H+[no(cov(B,x,P))]
                check('3.object',HH,any_(*(beats(B,W,x) for W in trims(L))))
                # W need only satisfy minimality for the two threshold tests.
                for w in range(1,len(L)):
                    for W in subsets(L,w):
                        G=HH+[any_(beats(A,W,T),beats(B,W,x)),cov(A,T,W),cov(B,x,W)]
                        if w<3:
                            check('3.W-small',G,'false')
                            continue
                        assert set(W).isdisjoint(c+d)
                        check('3.W-state',G+[beats(A,W,T)],all_(state(W,c,d),beats(A,W,T)))
                        J=''.join(g for g in N if g not in U+W)
                        assert set(little)<=set(J)
                        ds=dist(U,W,J)
                        if small==C: # The outsider with the new witness is now C.
                            ds[-1]=cov(C,J,U,W)
                        check('3.W-distinct',G+[fav(A,T,W)],all_(*ds))
        # Case II checks one row at a time: the witnessing cut need not
        # coincide for the two different rows.
        for k in C+D:
            H=neutral+[chosen(k,F,Q),no(cov(k,Q,L,U))]
            check('3.cut',H,all_(beats(k,L,U),beats(k,Q,U)))

finish()
