"""Literal checks for three sharp reserve-splitting obstructions (standard library only)."""
from functools import cache
from itertools import product
G=tuple(range(10)); I=tuple(range(4)); FULL=(1<<10)-1
def need(c,what='check failed'):
    if not c: raise ValueError(what)
@cache
def unpack(b):return tuple(g for g in G if b>>g&1)
@cache
def trims(b):return tuple(b^(1<<g)for g in unpack(b))

A=[
 (508,507,506,1017,1016,128,128,128,128,128),
 (771,130,1412,2184,2313,128,128,128,128,128),
 (397,265,133,664,663,149,128,128,128,128),
]
R=31; B=FULL^R
def mask(S):return sum(1<<g for g in S)
def val(i,b):return sum(A[i][g]for g in unpack(b))
def accepts(P):
 return all(val(i,P[i])>=val(i,T)for i in range(3)for j,C in enumerate(P)if i!=j for T in trims(C))
def allocations(blocks):
 for a in product(range(4),repeat=len(blocks)):
  P=tuple(sum(k for k,i in zip(blocks,a)if i==j)for j in range(4))
  if min(P)>0:yield P
def all_for_B():
 for a in product(range(3),repeat=5):
  P=tuple(sum(1<<k for k,i in enumerate(a)if i==j)for j in range(3))+(B,)
  if min(P)>0 and accepts(P):yield P
def check():
 completions=list(all_for_B())
 need(len(completions)==6 and all(set(P[:3])=={7,8,16}for P in completions),'unique response partition')
 compressed=list(P for P in allocations((1,2,4,8,16,B))if accepts(P))
 need(not any(P[-1]&B==B and P[-1]!=B for P in compressed),'not maximal')
 need(not any(any(P[-1]&t==t for t in (3,5,6))for P in compressed),'mistakenly unsplittable support')
 for t in (3,5,6):
  q=7^t
  split=(q+(B^(1<<5)),16,8+(1<<5),t)
  need(accepts(split),('split witness',t))
 # The three labels of the forced known triple form no feasible offer,
 # even if B may be split fully. Check all ways to distribute the remaining goods,
 # including allocating any of them to the fourth agent.
 for a in product(range(4),repeat=7):
  P=tuple(sum(1<<(k+3) for k,i in enumerate(a)if i==j)for j in range(4))
  Q=P[:3]+(P[-1]|7,)
  need(not accepts(Q),'one common offer would actually cover all three trims')
 print('PASS positive maximal five-offer requires splitting the reserve and distinct offers')
def check_two_split():
 global A
 A=[(447,254,194,702,1278)+(128,)*5,
    (2086,130,128,2346,2606)+(391,)*5,
    (388,136,253,643,642)+(128,)*5]
 Y=list(all_for_B())
 need(len(Y)==6 and all(set(P[:3])=={7,8,16}for P in Y),'known partition not unique')
 # Any allocation with >=4 reserve goods in one block can be relabelled
 # (all B copies have equal weight in all three rows) so 6789 stay together.
 H=B^(1<<5); h=1<<5
 one_move=[P for P in allocations((1,2,4,8,16,H,h))if accepts(P)]
 need(not any(P[-1]&B==B and P[-1]!=B for P in one_move),'not a maximal offer')
 need(not any(P[-1]&6==6 for P in one_move),'one-move repair actually exists')
 P=tuple(mask(S)for S in ((4,),(0,7,8,9),(3,5),(1,2,6)))
 need(accepts(P) and max((C&B).bit_count()for C in P)==3,'two-move witness')
 # The other two trims are supported with all five reserve labels kept intact.
 for T in ((0,1),(0,2)):
  u=7^mask(T)
  need(accepts((16,8,u|B,mask(T))),'other trim')
 print('PASS five equal reserve copies can require moving two out of their largest block')
def check_sharp_pair():
 global A
 A=[(763,290,288,1054,1055)+(192,)*5,
    (192,193,981,1175,1176)+(196,)*5,
    (193,192,981,1176,1175)+(196,)*5]
 Y=list(all_for_B())
 need(len(Y)==6 and all(set(P[:3])=={7,8,16}for P in Y),'known partition not unique')
 # If any three B labels occur together, we may make them 789.
 H=mask((7,8,9))
 q=(1,2,4,8,16,H,1<<5,1<<6)
 seen=0
 for P in allocations(q):
  # We only care about no proper feasible superset of B and no support of 01.
  if not (P[-1]&3==3 or (P[-1]&B==B and P[-1]!=B)):continue
  seen+=1
  need(not accepts(P),'unexpected containing three-part')
 need(seen==2334,('compressed allocation count',seen))
 P=tuple(mask(S)for S in ((4,8,9),(2,5,6),(3,7),(0,1)))
 need(accepts(P) and max((C&B).bit_count()for C in P)==2,'final witness')
 from collections import Counter
 counts=Counter()
 # 01 must be retained for the chooser; all other labels remain free.
 for a in product(range(4),repeat=8):
  R=tuple(sum(1<<(k+2)for k,i in enumerate(a)if i==j)for j in range(4))
  P=R[:3]+(R[-1]|3,)
  if not accepts(P):continue
  sizes=tuple((C&B).bit_count()for C in P)
  need(min(sizes[:3])>=1,'known owner misses reserve')
  counts[(sizes[-1],tuple(sorted(sizes,reverse=True)))]+=1
 need(counts=={(0,(2,2,1,0)):120,(1,(2,1,1,1)):240,(2,(2,1,1,1)):240},counts)
 print('PASS retaining a reserve triple fails; retaining a pair is the sharp worst case')
def check_no_one_residual_each():
 global A
 A=[(642,57,56,291,115)+(175,)*5,
    (114,57,181,300,56)+(60,)*5,
    (744,973,56,859,1718)+(229,)*5]
 need(list(all_for_B())==[(7,8,16,B)],'unique labeled B response')
 need(not any(P[-1]&B==B and P[-1]!=B and accepts(P)
              for P in allocations((1,2,4,8,16,B))),'not maximal')
 from collections import Counter
 counts=Counter()
 for a in product(range(4),repeat=8):
  R=tuple(sum(1<<(k+2)for k,i in enumerate(a)if i==j)for j in range(4))
  P=R[:3]+(R[-1]|3,)
  if accepts(P):
   pattern=tuple((p&31).bit_count()for p in P[:3])
   counts[(pattern, P[-1])]+=1
 need(counts=={((0,2,1),3):11,((0,1,2),3):11,((0,1,1),7):11},counts)
 print('PASS supporting 01 may require a known row to receive no old residual label')
if __name__=='__main__':
 check()
 check_two_split()
 check_sharp_pair()
 check_no_one_residual_each()
