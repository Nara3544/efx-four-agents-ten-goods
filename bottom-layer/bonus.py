
import sys
from itertools import product,permutations,combinations
from functools import lru_cache
import time

def formulas(k):
    # Four agents. Agents 0,1,2 are restricted. Agent 3 is unrestricted.
    # Their initial bundles indexed by the same numbers.
    N=range(4); G=range(k); M=range(1<<k)
    # representatives of a signed comparison modulo common bonus cancellation
    bits={}
    @lru_cache(None)
    def gt(i,x,y):
        if x==y: return -1   # variable 1 always true
        a,u=x; b,v=y
        if a==b: a=b=0
        L=(a,u&~v); R=(b,v&~u)
        sign=1 if L<R else -1
        key=(i, min(L,R), max(L,R))
        return bits.setdefault(key,len(bits)+2)*sign
    yield [1]
    for i in N:
        if i!=3:
            for j in range(i):
                yield [gt(i,(i,0),(j,0))]
        for g in G:
            yield [gt(i,(0,1<<g),(0,0))]
        if i==0:
            for g in range(k-1):
                yield [gt(0,(0,1<<g),(0,2<<g))]
        # disallow cycles in preference rankings
        for x,y,z in combinations(product(N,M),3):
            a=gt(i,x,y);b=gt(i,y,z);c=gt(i,z,x)
            yield [a,b,c]
            yield [-a,-b,-c]
    for p in permutations(N):
        for q in product(N,repeat=k):
            masks=[sum(1<<g for g in G if q[g]==j) for j in N]
            own=[(p[i],masks[i]) for i in N]
            # If this plan fails, at least one agent suffers an IR loss...
            c=[gt(i,(i,0),own[i]) for i in N]
            # ...or demands another bundle after removing one bonus...
            for i in (0,1,2):
                for g,j in enumerate(q):
                    if i!=j:
                        c.append(gt(i,(p[j],masks[j]^(1<<g)),own[i]))
            # ...or the exceptional agent demands a foreign augmented bundle.
            for j in sorted(set(q)):
                if j!=3: c.append(gt(3,own[j],own[3]))
            yield sorted(set(c))

if __name__=='__main__':
    from pysat.solvers import Solver
    import gzip
    k=int(sys.argv[1]); name=sys.argv[2] if len(sys.argv)>2 else "g4"
    t=time.time()
    with Solver(name=name,with_proof=True) as s:
        for c in formulas(k):
            s.add_clause(c)
        print("instance",k,name,s.nof_vars(),s.nof_clauses(),time.time()-t,flush=True)
        if s.solve() is not False:
            raise RuntimeError("solver did not return UNSAT")
        print("UNSAT",s.accum_stats(),time.time()-t,flush=True)
        with gzip.open(f"bonus{k}.drup.gz","wt",compresslevel=2) as out:
            for line in s.get_proof():
                if line and not line.startswith('d'):
                    out.write(line+"\n")
        print("wrote",time.time()-t,flush=True)

