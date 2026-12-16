"""Boundary checks: for a prescribed order the two end swaps cannot in general be omitted."""
import itertools as it
profiles=[[[5,4,4,2,1,1,5,5,5,5],[1,1,1,1,4,2,1,5,1,5],[8,9,2,5,2,2,11,9,9,9],[3,5,4,3,6,3,9,9,9,6]],[[5,4,3,3,1,1,5,5,5,5],[5,6,2,2,2,2,8,6,6,6],[1,5,1,5,1,7,8,1,7,7],[3,6,4,3,3,8,11,11,8,8]]]
def counts(rows):
    ans=[]
    for perm in ('0123','1023','0213','0132'):
        count=[0,0]
        for a in it.product(range(4),repeat=6):
            P=[[g for g,k in enumerate(a)if i==k]+[6+int(perm[i])]for i in range(4)]
            if all(sum(row[g] for g in P[i])>=max(sum(row[g] for g in b)-min(row[g] for g in b)for b in P)for i,row in enumerate(rows)):
                count[int(len(set(a))==4)]+=1
        ans.append((perm,count))
    return ans

for rows,needed in zip(profiles,['0132','1023']):
    for i,row in enumerate(rows):
        R,Q=row[:6],row[6:]
        if not (Q[i]>=max(R) and Q[i]+min(R)>=max(Q) and all(Q[j]<=Q[i] for j in range(i+1,4))):
            raise ValueError('matching or order fails')
    for p,num in counts(rows):
        print('required',needed,'tested',p,'empty allowed total',sum(num),'surjective',num[1])
        if not (num[1]>0 if p==needed else sum(num)==0):
            raise ValueError('unexpected count')
