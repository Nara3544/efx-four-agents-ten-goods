#!/usr/bin/env python3
"""Positive, nondegenerate 4x10 obstruction to a stronger block extension."""
from itertools import product

# Old blocks A={0,1,2,3}, B={4,5,6}, C={7}, D={8}, new good t=9.
# The first two rows agree on the unique least item; the last two do not.
base = (
    (20,2,2,2, 22,2,2, 30,30, 1),
    (20,2,2,2, 22,2,2, 30,30, 1),
    (35,5,5,5, 40,5,5, 56, 5,17),
    (35,5,5,5, 40,5,5,  5,56,17),
)
old = ((0,1,2,3), (4,5,6), (7,), (8,))
blocks = old + ((9,),)
split = ((0,1,2,3,5,6), (7,), (4,9), (8,))


def is_efx(v, bundles):
    for i, row in enumerate(v):
        own = sum(row[g] for g in bundles[i])
        for b in bundles:
            for g in b:
                if own < sum(row[h] for h in b if h != g):
                    return False
    return True


def assign(owners):
    return tuple(tuple(g for j, block in zip(owners, blocks) if j == i for g in block)
                 for i in range(4))


def check(v, generic):
    if not is_efx(v, old):
        raise ValueError('original allocation was not EFX')
    if tuple(i for i, row in enumerate(v) if min(row) == row[9]) != (0, 1):
        raise ValueError('unexpected set of observers')
    if generic:
        for row in v:
            sums = {sum(row[g] for g in range(10) if (m >> g) & 1) for m in range(1024)}
            if len(sums) != 1024:
                raise ValueError('tied bundles')
    tested = 0
    for dest in product(range(4), repeat=5):
        if is_efx(v, assign(dest)):
            raise ValueError(f'found an intact-block extension {dest}')
        tested += 1
    if sorted(g for b in split for g in b) != list(range(10)) or not is_efx(v, split):
        raise ValueError('not a complete EFX allocation')
    if any(sum(row[g] for g in split[i]) < sum(row[g] for g in old[i])
           for i, row in enumerate(v)):
        raise ValueError('agent lost utility')
    print(f'PASS: generic={generic}, all {tested} intact-block placements fail; '
          'splitting blocks permits EFX with no loss.')


if __name__ == '__main__':
    check(base, False)
    # Every sum over the tie-break terms is in [0,1023].
    perturbed = tuple(tuple(1024*x + (1 << g) for g,x in enumerate(row)) for row in base)
    check(perturbed, True)

