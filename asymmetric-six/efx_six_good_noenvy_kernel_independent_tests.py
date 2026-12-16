from efx_six_good_noenvy_kernel import Replay as R, F, base as B, ZERO, fm_unsat as fm
from random import Random
from itertools import combinations
def accept_bad_prefix(z, name):
    try: R(z).run()
    except ValueError as e:
        # For attacks that could otherwise reach the root, insist on rejecting the offending rule itself
        # rather than just ending with a root that was not marked false.
        assert 'root not an unconditional contradiction' not in str(e), (name,e)
        print('REJECT',name)
        return
    raise AssertionError(name)
X=['variable',[0]]
Z=['number',['0']]
one=['number',['1']]
tw=['number',['2']]
q_ge=['>=',[0,1]]
q_gt=['>',[0,1]]
q_le=['<=',[0,1]]
q_lt=['<',[0,1]]
# All formulas below are constructed as local forbidden rules; they would prove
# contradiction after appending assumptions x>=0 and x<0 if unsoundly accepted.
cases=[
('invent strict strengthening from a weak hypothesis',[X,Z,q_ge,['hypothesis',[2]],q_gt,['th-lemma',[3,4]],['false',[]],['lemma',[5,6]]]),
('drop a tracked hypothesis in a Boolean lemma',[X,Z,q_gt,['hypothesis',[2]],q_le,['hypothesis',[4]],['false',[]],['th-lemma',[3,5,6]],['lemma',[7,6]]]),
('rewrite x>=0 to x>0',[X,Z,q_ge,q_gt,['=',[2,3]],['rewrite',[4]]]),
('rewrite unsatisfiable propositional claim about a fresh row',[X,Z,q_gt,['false',[]],['=',[2,3]],['rewrite',[4]]]),
('proof node improper as a term child',[X,Z,q_gt,['hypothesis',[2]],['not',[3]],['false',[]],['lemma',[3,5]]]),
('unit resolution with missing complementary premise',[X,Z,q_gt,q_ge,['hypothesis',[2]],['hypothesis',[3]],['false',[]],['unit-resolution',[4,5,6]]]),
('wrong Boolean modus ponens direction',[X,Z,q_gt,q_ge,['=',[2,3]],['hypothesis',[4]],['hypothesis',[3]],['mp',[6,5,2]]]),
('non-positional congruence',[X,Z,one,['=',[0,2]],['hypothesis',[3]],q_gt,['>',[1,2]],['=',[5,6]],['monotonicity',[4,7]]]),
('false transitivity across mismatched midpoint',[X,Z,one,tw,['=',[0,1]],['=',[2,3]],['=',[0,3]],['hypothesis',[4]],['hypothesis',[5]],['trans',[7,8,6]]]),
('disallowed not-or elimination for literal outside disjunction',[X,Z,q_ge,q_gt,['or',[2,3]],['not',[4]],['hypothesis',[5]],['false',[]],['not-or-elim',[6,7]]]),
('negative index term',[X,Z,['>',[-1,0]]]),
('Boolean masquerades as variable integer index',[['variable',[False]]]),
('integer numeral token disallowed',[['number',[1]]]),
('float numeral token disallowed',[['number',[1.0]]]),
('NaN numeral rejected',[['number',['nan']]]),
]
for name,z in cases: accept_bad_prefix(z,name)
# Diophantine-looking denominator check: solve existential over rationals, not integers.
v=list(ZERO);v[0]=F(3);v[-1]=F(-1);v=tuple(v);n=tuple(-f for f in v)
assert not fm(((False,v),(False,n)))
assert fm(((True,v),(False,n)))
# Random independent exact one- and two-dimensional comparison, with strict ties.
r=Random(8675309)
def precise2(orig):
    # Eliminate y independently as explicit lower/upper affine functions of x.
    lows=[]; highs=[]; xonly=[]
    for a,b,c,strict in orig:
        if not b:xonly.append((a,c,strict));continue
        line=(-a/b,-c/b,strict)
        if b>0:lows.append(line)
        else:highs.append(line)
    for slo,ilo,zlo in lows:
        for shi,ihi,zhi in highs:
            xonly.append((shi-slo,ihi-ilo,zhi or zlo))
    lb=None;ub=None
    for a,c,z in xonly:
        if not a:
            if c<0 or (c==0 and z):return True
            continue
        u=-c/a
        if a>0:
            if lb is None or u>lb[0]:lb=(u,z)
            elif u==lb[0]:lb=(u,z or lb[1])
        else:
            if ub is None or u<ub[0]:ub=(u,z)
            elif u==ub[0]:ub=(u,z or ub[1])
    return bool(lb and ub and (lb[0]>ub[0] or lb[0]==ub[0] and (lb[1] or ub[1])))
for trial in range(2300):
    orig=[(F(r.randrange(-4,5),r.randrange(1,5)),F(r.randrange(-4,5),r.randrange(1,5)),F(r.randrange(-5,6),r.randrange(1,5)),bool(r.randrange(2)))
          for _ in range(r.randrange(0,11))]
    low=[]
    for a,b,c,z in orig:
        v=list(ZERO);v[0]=a;v[1]=b;v[-1]=c
        low.append((z,tuple(v)))
    assert fm(tuple(low))==precise2(orig),orig
print('PASS 2300 exact independent two-variable strict Fourier–Motzkin comparisons')
# Verify regenerated basis using different labeled-block enumeration and direct
# non-normalizing literal construction. Duplicate removal is explicit.
from itertools import permutations
G=set(range(6))
truth=set()
def vec(i,plus,minus,c=0):
    v=[F(0)]*25
    for p in plus:v[6*i+p]+=1
    for q in minus:v[6*i+q]-=1
    v[-1]=F(c);return tuple(v)
partitions=set()
for a in range(1,4):
    for A in combinations(range(6),a):
        U=G-set(A)
        for b in range(1,min(3,len(U)-2)+1):
            for B_ in combinations(sorted(U),b):
                V=U-set(B_)
                for c in range(1,min(3,len(V)-1)+1):
                    for C_ in combinations(sorted(V),c):
                        groups=(A,B_,C_,tuple(sorted(V-set(C_))))
                        partitions.add(groups)
                        literals={('q',True,vec(1,A,B_))}
                        for i,j in permutations(range(4),2):
                            if len(groups[j])==1: continue
                            for T in combinations(groups[j],len(groups[j])-1):
                                literals.add(('q',True,vec(i,T,groups[i])))
                        truth.add(('or',frozenset(literals)) if len(literals)>1 else next(iter(literals)))
assert len(partitions)==1560
for i in range(4):
    truth.add(('eq-linear',vec(i,G,(),-1)))
    for g in G:truth.add(('q',True,vec(i,(g,),())))
for g in range(5):truth.add(('q',False,vec(1,(g+1,),(g,))))
assert truth==B()
print('PASS exact regeneration equality',len(truth),'distinct asserted formulas')
