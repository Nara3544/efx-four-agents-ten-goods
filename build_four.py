#!/usr/bin/env python3
"""Build a replayable exact EFX0 decision tree for four agents and four good types.

Run: python build_four.py 3 3 2 2 --out 3322.bin
Requires numpy. An independent stdlib checker should be used on the output.
"""
import argparse, collections, functools, itertools, math, time
import numpy as np

N = 4
P = list(itertools.permutations(range(N)))
E = np.eye(N, dtype=np.int32)
ALL_ORDERS = list(itertools.combinations_with_replacement(range(24), 4))


def allocate(ms):
    def comps(m):
        return np.array([(i,j,k,m-i-j-k) for i in range(m+1)
                         for j in range(m-i+1) for k in range(m-i-j+1)], dtype=np.int32)
    grid = [comps(m) for m in ms]
    ids = np.indices(tuple(len(g) for g in grid)).reshape(4,-1)
    a = np.stack([g[i] for g, i in zip(grid, ids)], axis=2)
    a = a[np.all(a.sum(axis=2) > 0, axis=1)]
    # Prioritize even bundle sizes, then diversified bundles.
    score = (a.sum(axis=2)**2).sum(axis=1) * 100 + (a**2).sum(axis=(1,2))
    return a[np.argsort(score, kind='stable')]


def canonical(ms):
    autos = [p for p in P if all(ms[p[i]] == ms[i] for i in range(N))]
    maps = [[P.index(tuple(p[k] for k in a)) for a in P] for p in autos]
    for o in ALL_ORDERS:
        if all(tuple(sorted(m[i] for i in o)) >= o for m in maps[1:]):
            yield o


def dot(x, y):
    return x[0]*y[0]+x[1]*y[1]+x[2]*y[2]+x[3]*y[3]


def unit(x):
    g=math.gcd(*x)
    return tuple(v//g for v in x) if g>1 else tuple(x)


def top_rays(order):
    p=P[order]
    return tuple(sorted(tuple(int(j in p[:k]) for j in range(N)) for k in range(1,5)))


def split(rays, d, faces):
    # Exact conic clipping. Retaining superfluous rays is safe, but to keep
    # the tree small intersect only adjacent edges (determined by common faces).
    s = [dot(v,d) for v in rays]
    assert min(s)<0<max(s)
    support=[sum(1<<k for k,f in enumerate(faces) if dot(v,f)==0) for v in rays]
    crossings=set()
    for i, c in enumerate(s):
        if c<=0: continue
        for j, e in enumerate(s):
            if e>=0: continue
            both=support[i]&support[j]
            if any(k!=i and k!=j and mark&both==both for k,mark in enumerate(support)): continue
            a,b=rays[i],rays[j]
            crossings.add(unit(tuple(c*y-e*x for x,y in zip(a,b))))
    return tuple(tuple(sorted(crossings | {v for x,v in zip(s,rays) if u*x>=0})) for u in (1,-1))


class Builder:
    def __init__(self, ms, output):
        self.ms = ms
        self.output = output
        self.allocs = a = allocate(ms)
        self.scoreboard = collections.Counter()
        self.start = time.monotonic()
        self.initial = initial = [top_rays(o) for o in range(24)]
        self.base = []
        self.ray_masks = {}
        self.bundles = np.unique(a.reshape((-1,4)),axis=0)
        self.bundle_id = {tuple(b): i for i,b in enumerate(self.bundles)}
        self.bundle_labels = np.array([[self.bundle_id[tuple(row)] for row in v] for v in a])
        # Least-valued item type in each possible nonempty block, given the order.
        self.least = np.array([np.where(self.bundles[:,o]>0, list(o),-1) for o in P])
        self.least = np.array([[row[row>=0][-1] for row in z] for z in self.least])
        self.last = self.least[:,self.bundle_labels]
        for rays in initial:
            self.base.append(self.mask(rays))

    def masks(self,v):
        if v not in self.ray_masks:
            if min(v)<0 or max(v)>2**57:
                raise OverflowError("values exceed safe search limits; no certificate produced")
            val = self.bundles @ np.array(v,dtype=np.int64)
            residual = val - np.where(self.bundles > 0, v, max(v)+1).min(axis=1)
            label = self.bundle_labels
            ok = val[label] >= residual[label].max(axis=1)[:,None]
            self.ray_masks[v] = tuple(int.from_bytes(arr, 'little') for arr in np.packbits(ok.T,axis=1,bitorder='little'))
        return self.ray_masks[v]

    def mask(self,rays):
        return [functools.reduce(int.__and__, col) for col in zip(*(self.masks(v) for v in rays))]

    def write_leaf(self,j,depth):
        self.scoreboard['leaf']+=1
        self.scoreboard['depth'] = max(depth,self.scoreboard['depth'])
        a=self.allocs[j].ravel().tolist()
        self.output.write(bytes([16 * x + y for x,y in zip(a[::2],a[1::2])]))

    def visit(self,orders,rays,robust,faces,depth=0):
        common=robust[0]&robust[1]&robust[2]&robust[3]
        if common:
            self.write_leaf((common & -common).bit_length()-1,depth)
            return
        # Choose a central allocation keeping as many agents robust as possible.
        inner=[]
        for i,vs in enumerate(rays):
            c=unit(tuple(map(sum,zip(*vs))))
            inner.append(self.masks(c)[i])
        candidates=inner[0]&inner[1]&inner[2]&inner[3]
        if not candidates:
            raise RuntimeError(("no EFX for centre among nonempty assignments",orders,rays))
        for k in (3,2,1):
            better=0
            for sub in itertools.combinations(range(4),k):
                better |= functools.reduce(int.__and__, (robust[i] for i in sub))
            if better & candidates:
                candidates &= better
                break
        best=None
        for w in range(6):
            if not candidates: break
            bit=candidates&-candidates
            candidates ^= bit
            j=bit.bit_length()-1
            a=self.allocs[j]
            options=[]
            for i in range(4):
                if robust[i]&bit: continue
                for jj in range(4):
                    if i==jj: continue
                    d=unit(tuple(map(int, a[i]-a[jj]+E[self.last[orders[i],j,jj]])))
                    signs=[dot(d,v) for v in rays[i]]
                    if min(signs)<0:
                        options.append((sum(x<0 for x in signs),-sum(x==0 for x in signs), sum(map(abs,d)),i,d))
            options=list(set(options))
            proposal=(len(options),min(options))
            if best is None or proposal<best: best=proposal
            if len(options)==1: break
        _,(_,_,_,i,d)=best
        self.output.write(bytes([255,i]+[x+16 for x in d]))
        child=split(rays[i],d,faces[i])
        assert max(len(v) for v in child)<500
        for side in child:
            childr=rays[:]; childr[i]=side
            masks=robust[:]; masks[i]=self.mask(side)[i]
            newfaces=faces[:]; newfaces[i]=faces[i]+[d]
            self.visit(orders,childr,masks,newfaces,depth+1)

    def run(self):
        self.output.write(b'EFX10'+bytes(self.ms))
        bases=list(canonical(self.ms))
        print(self.ms,len(self.allocs),len(bases),"roots",flush=True)
        for j,orders in enumerate(bases):
            faces=[[tuple(map(int,E[x]-E[y])) for x,y in zip(P[o],P[o][1:])]+[tuple(map(int,E[P[o][-1]]))] for o in orders]
            self.visit(orders,[self.initial[o] for o in orders],[self.base[o][i] for i,o in enumerate(orders)],faces)
        print("done",j+1,dict(self.scoreboard),len(self.ray_masks),'rays',round(time.monotonic()-self.start,2),'s',flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument("ms",nargs=4,type=int)
    ap.add_argument("--out",required=True)
    args=ap.parse_args()
    if min(args.ms)<1 or sum(args.ms)!=10: ap.error("four positive counts summing to ten required")
    with open(args.out,"wb") as f: Builder(tuple(args.ms),f).run()
