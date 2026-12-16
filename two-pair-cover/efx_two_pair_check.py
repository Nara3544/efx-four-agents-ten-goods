"""Local exact checks for the two distinct pair-dominant labels theorem.
Requires Python 3, libz3.so.4. Run without -O. Rows A and B have top x,
rows C and D have top y. All rows are normalized to top=1 with weak caps.
A set is a string of distinct labels; empty value is zero. In every allocation
check, all 30 deletion inequalities are generated, including zero-valued items.
"""
import ctypes as c
from itertools import combinations, product
from collections import Counter
z=c.CDLL("libz3.so.4")
ptr=c.c_void_p
def zfun(name, rt, *arg):
    f=getattr(z, 'Z3_'+name)
    f.argtypes=arg; f.restype=rt
    return f
zcfg=zfun('mk_config',ptr)
zctx=zfun('mk_context',ptr,ptr)
zdel=zfun('del_context',None,ptr)
zdc=zfun('del_config',None,ptr)
zeval=zfun('eval_smtlib2_string',c.c_char_p,ptr,c.c_char_p)
print(zfun('get_full_version',c.c_char_p)().decode())
cfg=zcfg()
M='abcdefghxy';N=M[:8];rows='ABCD'
A,B,C,D=rows; x,y='xy'; one='1'
def subsets(S,n):return [''.join(U) for U in combinations(S,n)]
def trims(S):return [S.replace(g,'') for g in S]
def op(sym,*p): return '('+sym+' '+' '.join(p)+')'
def conj(*p):return op('and',*p) if p else 'true'
def disj(*p):return op('or',*p) if p else 'false'
def neg(p):return op('not',p)
def ge(a,b):return op('>=',a,b)
def gt(a,b):return op('>',a,b)
def v(i,S):
    assert len(set(S))==len(S)
    if len(S)<2:return i+S if S else '0'
    return op('+',*(i+g for g in sorted(S)))
def pref(i,S,T):return ge(v(i,S),v(i,T))
def imp(i,S,T):return gt(v(i,S),v(i,T))
def high(i,S):return gt(v(i,S),one)
def cap(i,S):return ge(one,v(i,S))
def cov(i,S,T):return conj(*(pref(i,S,Z) for Z in trims(T)))
def fav(i,S,*Ts):return conj(*(pref(i,S,T) for T in Ts))
def safe(T,who=rows):return [cap(i,Z) for i in who for Z in trims(T)]
def efx(*alloc):
    assert len(alloc)==4 and all(alloc) and sorted(''.join(alloc))==sorted(M)
    return conj(*(cov(i,S,T) for i,S in zip(rows,alloc) for T in alloc if S!=T))
import sys
strong='--full-pair-cap' in sys.argv
print('all pairs outside designated singleton' if strong else 'residual pairs only')
base=[]
for i,t in zip(rows,'xxyy'):
    base += [ge(i+g,'0') for g in M]+[op('=',i+t,one)]
    base += [cap(i,g) for g in M]
    base += [cap(i,P) for P in subsets(M.replace(t,'') if strong else N,2)]
header='(set-logic QF_LRA)\n'+'\n'.join('(declare-const '+i+g+' Real)' for i in rows for g in M)
cnt=Counter();feas=Counter()
def prove(n,H,K):
    c0=zctx(cfg)
    s=header+'\n(assert '+conj(*base,*H)+')\n(check-sat)\n(assert '+neg(K)+')\n(check-sat)'
    out=zeval(c0,s.encode()).decode().split()
    assert out in [['sat','unsat'],['unsat','unsat']],(n,out,zeval(c0,b'(get-model)').decode())
    cnt[n]+=1;feas[n]+=out[0]=='sat'
    zdel(c0)


# First cut: abstract acceptance relation and a normalized utility self-cut.
def cross(H):
    return [(i,j) for i,j in product(rows,repeat=2)
            if (i in 'AB')!=(j in 'AB') and 0 in H[i] and 1 in H[j]]
npatterns=0
for pattern in product([(0,),(1,),(0,1)],repeat=4):
    if set().union(*pattern)!={0,1}:continue
    assert cross(dict(zip(rows,pattern)))
    npatterns+=1
assert npatterns==79
print('cross acceptance patterns',npatterns)
for a in range(1,8):
    S,T=N[:a],N[a:]
    # If side S is covered by its own maximizing row i in a w-self-EFX cut,
    # all rows value every trim of T below that row's S (and vice versa).
    for i in [A,C]:
        J=[ge(v(i,S),v(j,U)) for j in rows for U in trims(T)]
        prove('max row',J,cov(i,S,T))
    for i in [A,C]:
        j=C if i==A else A
        K=[cov(i,S,T),cov(j,T,S)]+safe(S)+safe(T)
        prove('cross cut',K,efx(S,x,T,y) if i==A else efx(T,x,S,y))
    for i in [A,C]:
        prove('favorite accepts',[pref(i,S,T)],cov(i,S,T))
    # If a violating trim exists and has value above 1, so does a maximizing
    # opposite side. This is numerical; minimal subsets are a finite-set fact.
    prove('extract charges',[ge(v(A,S),v(C,Z)) for Z in trims(T)]+[neg(cov(C,y,T))],high(A,S))


# Two disjoint minimal charges: cross-group and <=1 spare within-group.
for a,b in [(3,3),(3,4),(4,3),(3,5),(5,3),(4,4)]:
    S,R,L=N[:a],N[a:a+b],N[a+b:]
    H=safe(S)+safe(R)+[high(A,S)]
    prove('cross',H+[high(C,R)],efx(S,x+L[:1],R,y+L[1:]))
    if len(L)<=1:
        for AA,BB,CC in [(S,R,x+L),(x+L,R,S),(S,x+L,R)]:
            prove('no two spares',H+[high(B,R),fav(C,CC,AA,BB)],efx(AA,BB,CC,y))
# Two distinct active X rows taking triples.
S,R,p,q=N[:3],N[3:6],N[6],N[7]
H=[high(A,S),high(B,R)]
J=x+p+q; X=x+q; U=R+p; V=S+p
if not strong:
    for r,s in [(p,q),(q,p)]:
        prove('early Y rescue',H+[high(D,x+r)],efx(S,R,y+s,x+r))
H += [cap(i,x+r) for i in 'CD' for r in (p,q)] if not strong else []
for AA,BB,CC in [(S,R,J),(J,R,S),(S,J,R)]:
    prove('both strong',H+[cov(A,S,J),cov(B,R,J),fav(C,CC,AA,BB)],efx(AA,BB,CC,y))
def optimal(W,Z):
    assert not set(W)&set(Z) and len(W)==3 and len(Z)==3
    return neg(conj(high(A,W),high(B,Z),gt(op('+',v(A,W),v(B,Z)),op('+',v(A,S),v(B,R)))))
for W in trims(V):
    prove('own A',H+[optimal(W,R)],pref(A,S,W))
for Z in trims(U):
    prove('own B',H+[optimal(S,Z)],pref(B,R,Z))
# Local restrictions on D follow from no cross pair: every residual triple
# is automatically minimal if charged, and S,R are charged by X rows.
HB=H+[neg(cov(B,R,J)),pref(B,q,p),cov(A,S,V),cov(B,R,U)]
prove('weak B',HB,imp(B,X,R))
K=HB+[cov(A,S,U)]+safe(U,D)
for AA,BB,CC,F in [(S,U,X,[]),(S,X,U,[]),(X,U,S,[cov(A,X,U)]),(U,X,S,[neg(cov(A,X,U))])]:
    prove('direct menu',K+F+[fav(C,CC,AA,BB)],efx(AA,BB,CC,y))
K=HB+[neg(cov(A,S,U)),cov(A,S,J)]
prove('forced swap',K,imp(A,R,S))
prove('after swap',K+[optimal(R,Z) for Z in trims(V)],cov(B,R,V))
for AA,BB,CC in [(V,R,X),(R,X,V),(V,X,R)]:
    prove('swap menu',K+[cov(B,R,V),fav(C,CC,AA,BB)]+safe(V,D),efx(AA,BB,CC,y))
# p less valuable for B, t less valuable for A. Both tests fail.
for t,u in [(p,q),(q,p)]:
    F=HB+[neg(cov(A,S,J)),pref(A,u,t),neg(cov(A,S,U)),neg(cov(B,R,S+t))]
    pairs=[(W,Z) for W in subsets(R+p+q,3) for Z in subsets(S+p+q,3) if not set(W)&set(Z)]
    improve=disj(*(conj(imp(A,W,S),imp(B,Z,R)) for W,Z in pairs))
    prove('two weak simultaneous',F,improve)
    prove('two weak impossible',F+[optimal(W,Z) for W,Z in pairs],'false')


# Sole active row A. Sides W,V are a constrained A-self-EFX cut.
# Any non-A charged triple inside a side is a global minimal charge
# disjoint from an A minimal charge on the opposite side (hand argument).
for a in (3,4,5):
    W,V=N[:a],N[a:]; p=W[0]; Q=W[1:]
    H=[high(A,W),high(A,V),cov(A,W,V),cov(A,V,W)]
    H += [cap(i,U) for i in 'BCD' for Z in (W,V) for U in subsets(Z,3)]
    def covers_cut(i,K):return conj(cov(i,K,W),cov(i,K,V))
    J=H+[covers_cut(i,x) for i in 'CD']
    for b,s in [(W,V),(V,W)]:
        prove('sole both low',J+[pref(B,b,s)],efx(s,b,y,x))
    # D is chosen to have d_D > v_D(x), with d_D>1 taking priority,
    # i.e., d_C<=1 or d_D>1; Q realizes d_D.
    K=H+[imp(D,Q,x),covers_cut(D,Q),disj(covers_cut(C,y),high(D,Q))]
    prove('sole D covers p',K,pref(D,Q,p))
    prove('sole A D',K,conj(cov(A,V,Q),cov(A,V,x+p),cov(D,Q,V),cov(D,Q,x+p)))
    if len(V)<=4:
        prove('sole V small',K,efx(V,x+p,y,Q))
    else:
        prove('sole d_C',K,covers_cut(C,y))
        prove('sole V large before',K+[cov(B,x+p,V)],efx(V,x+p,y,Q))
        prove('sole V large swap',K+[neg(cov(B,x+p,V))],efx(x+p,V,y,Q))
        prove('sole V large chain',K,conj(pref(A,x+p,W),cov(A,W,V)))


for name in cnt: print(name, cnt[name],feas[name])
print('total',sum(cnt.values()),sum(feas.values()))
zdc(cfg)
