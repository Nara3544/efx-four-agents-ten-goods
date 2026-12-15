#!/usr/bin/env python3
"""Replay four-type EFX0 certificates. Only Python 3.10+ stdlib is needed.

No generator imports, linear programming solvers, floating point arithmetic or
randomness. A ray recomputation uses cofactors of triples of normals in R^4.
"""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path


def ensure(test, msg):
    if not test:
        raise ValueError(msg)


def canonical_roots(ms):
    # Enumerate every labelled ranking profile, quotient by permutations of the
    # four agents and by multiplicity-preserving relabellings of the types.
    orders = list(permutations(range(4)))
    relabels = [g for g in orders if tuple(ms[j] for j in g) == ms]
    left = {tuple(sorted(p)) for p in product(range(24), repeat=4)}
    representatives = []
    for p in sorted(left):
        if p not in left:
            continue
        representatives.append(p)
        orbit = set()
        for g in relabels:
            renamed = [orders.index(tuple(g[j] for j in orders[k])) for k in p]
            orbit.add(tuple(sorted(renamed)))
        ensure(min(orbit) == p and orbit <= left, "invalid orbit")
        left -= orbit
    ensure(not left, "incomplete root set")
    return [tuple(orders[k] for k in p) for p in representatives]


def ranked(order):
    # v[order[0]] >= ... >= v[order[3]] >= 0
    faces = []
    for i, k in enumerate(order):
        v = [0]*4
        v[k] = 1
        if i < 3:
            v[order[i+1]] = -1
        faces.append(tuple(v))
    return tuple(sorted(faces))


def det(a,b,c,d,e,f,g,h,i):
    return a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g)


@lru_cache(maxsize=200000)
def minors(a,b,c):
    x = []
    for j in range(4):
        y = [r[k] for r in (a,b,c) for k in range(4) if k != j]
        x.append((-1)**j * det(*y))
    g = gcd(*x)
    return tuple(t//g for t in x) if g else ()


@lru_cache(maxsize=200000)
def extreme(faces):
    # Every nonzero extreme direction is pinned down by three independent
    # active normals, since the cone is pointed (subset of the orthant).
    rays = set()
    for a,b,c in combinations(faces,3):
        v = minors(a,b,c)
        if not v:
            continue
        if max(v) <= 0:
            v = tuple(-j for j in v)
        if min(v) < 0 or v in rays:
            continue
        x,y,z,w = v
        if all(a*x+b*y+c*z+d*w >= 0 for a,b,c,d in faces):
            rays.add(v)
    ensure(rays, "cone with no nonzero rays")
    return tuple(rays)


def read_exact(f,n):
    buf = f.read(n)
    ensure(len(buf)==n, "truncated tree")
    return buf


@lru_cache(maxsize=200000)
def accepts(row_index, allocation, rays):
    for x,y,z,w in rays:
        v = (x,y,z,w)
        a,b,c,d = allocation[row_index]
        own = x*a + y*b + z*c + w*d
        for j,row in enumerate(allocation):
            if j == row_index:
                continue
            foreign = x*row[0]+y*row[1]+z*row[2]+w*row[3]
            for t,qty in enumerate(row):
                if qty and own < foreign-v[t]:
                    return False
    return True


def replay(file, expected=None):
    stats = Counter()
    with open(file,'rb') as f:
        ensure(read_exact(f,5)==b"EFX10", "bad magic")
        ms = tuple(read_exact(f,4))
        ensure(min(ms)>0 and sum(ms)==10, "bad multiplicities")
        if expected is not None:
            ensure(ms==expected,"unexpected multiplicities")

        def visit(faces,depth=0):
            head = read_exact(f,1)[0]
            if head == 255:
                stats['cuts'] += 1
                part = read_exact(f,5)
                who = part[0]
                ensure(who<4, "bad row index")
                for sign in (1,-1):
                    normal = tuple(sign*(j-16) for j in part[1:])
                    child = faces[:]
                    child[who] = tuple(sorted((*faces[who], normal)))
                    visit(child,depth+1)
            else:
                stats['leaves'] += 1
                stats['depth']=max(stats['depth'],depth)
                flat = [digit for octet in bytes([head])+read_exact(f,7)
                        for digit in divmod(octet,16)]
                alloc = tuple(tuple(flat[t:t+4]) for t in range(0,16,4))
                ensure(tuple(map(sum,zip(*alloc))) == ms, "incomplete allocation")
                for i in range(4):
                    if not accepts(i,alloc,extreme(faces[i])):
                        raise ValueError(f'non-EFX leaf at position {f.tell()}')

        for profile in canonical_roots(ms):
            stats['roots'] += 1
            visit([ranked(p) for p in profile])
        ensure(f.read(1)==b'', "trailing bytes")
        ensure(stats['leaves']==stats['roots']+stats['cuts'], "incomplete forest")
    return ms,stats


def check_all(directory):
    # Every positive split of 10 into four counts up to relabelling.
    cases = sorted({tuple(sorted(m, reverse=True)) for m in product(range(1,8),repeat=4)
                    if sum(m)==10})
    ensure(len(cases)==9,"multiplicity census mismatch")
    for ms in cases:
        name=Path(directory) / ("".join(map(str,ms))+".bin")
        print("PASS", *replay(name,ms), flush=True)


if __name__ == '__main__':
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("path",type=Path,help="one certificate file or directory with all nine")
    arg=ap.parse_args()
    if arg.path.is_dir():
        check_all(arg.path)
    else:
        print("PASS", *replay(arg.path))
