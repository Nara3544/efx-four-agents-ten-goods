#!/usr/bin/env python3
"""A Pareto-maximal partial EFX allocation need not yield an EFX completion."""
from itertools import product

rows = (
    (100,20,110,20,4,1,1),
    (20,100,20,110,1,4,1),
    (70,85,100,20,1,1,20),
    (85,70,20,100,1,1,20),
)
N = range(4)


def utilities(owners):
    bundles = [[g for g, dest in enumerate(owners) if dest == i] for i in N]
    own = tuple(sum(r[g] for g in bundles[i]) for i, r in enumerate(rows))
    for b in bundles:
        for g in b:
            for i, r in enumerate(rows):
                if sum(r[h] for h in b if h != g) > own[i]:
                    return None
    return own


initial = utilities((0,1,2,3))
partial = utilities((0,1,2,3,0,1))
complete = utilities((0,1,2,3,0,0,1))
if initial != (100,100,100,100) or partial != (104,104,100,100) or complete != (105,101,100,100):
    raise ValueError('unexpected utility or EFX failure')
count = 0
for old in product(N, repeat=4):
    for extra in product(range(-1,4), repeat=3):
        u = utilities(old + extra)
        if u is None or any(a < b for a, b in zip(u, partial)):
            continue
        if u != partial or -1 not in extra:
            raise ValueError(f'counterexample: {old}, {extra}, {u}')
        count += 1
print(f"PASS: 32,000 partial or complete assignments checked; {count} meets the partial floor.")

