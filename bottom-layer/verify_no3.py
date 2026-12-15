#!/usr/bin/env python3
"""A limit of the two-bonus extension with a monotone exceptional observer.

Three additive agents agree on a bottom tier of size three. The fourth
has explicitly specified normalized monotone values. The original four
blocks admit EFX0, but no EFX0 extension keeps them intact. This does
not obstruct ordinary EFX0: splitting one or more old blocks works.
"""
from itertools import product

ROWS = (
    (53, 36, 1, 43, 16, 13, 5),
    (1, 21, 7, 4, 16, 9, 18),
    (1, 25, 47, 19, 4, 16, 5),
)
EXCEPTION = (
    (3, 9, 11, 27, 6, 29, 17, 31),
    (2, 10, 8, 25, 14, 24, 23, 28),
    (1, 13, 15, 19, 12, 18, 16, 30),
    (0, 7, 5, 22, 4, 21, 20, 26),
)
OLD = (3, 12, 48, 64)  # {0,1}, {2,3}, {4,5}, {6}
BONUSES = (128, 256, 512)


def additive(row, mask):
    # Totals of the old blocks are 2*(100 + row[block]).
    a, b, c, d, x, y, z = row
    v = (100+a, 100+a, 100+b, 100+b, 100+c, 100+c, 200+2*d, 2*x, 2*y, 2*z)
    return sum(g for i, g in enumerate(v) if mask >> i & 1)


def exceptional(mask):
    bonus = mask >> 7
    bases = [i for i, block in enumerate(OLD) if block & mask]
    if len(bases) >= 2:
        return 100
    if not bases:
        return min(row[bonus] for row in EXCEPTION)
    i = bases[0]
    if bonus == 0 and OLD[i] & mask != OLD[i]:
        return 0
    return EXCEPTION[i][bonus]


def check(strict=False):
    V = [[additive(row, s) for s in range(1024)] for row in ROWS]
    V.append([exceptional(s) for s in range(1024)])
    if strict:
        # Positive binary perturbation preserves every strict comparison;
        # item 6 outranks every singleton in the old two-good blocks.
        V = [[1024*value + s for s, value in enumerate(row)] for row in V]
        if any(len(set(row)) != 1024 for row in V):
            raise ValueError("tied bundle values")
    for row in V:
        if row[0] or any(row[s] > row[s | (1 << i)] for s in range(1024) for i in range(10)):
            raise ValueError("normalization or monotonicity failure")
    for row in V[:3]:
        if min(row[1 << i] for i in range(7)) <= max(row[b] for b in BONUSES):
            raise ValueError("not a strict bottom tier")
    targets = [[max((row[s ^ (1 << i)] for i in range(10) if s >> i & 1), default=0)
                for s in range(1024)] for row in V]

    def efx(blocks):
        return all(V[i][blocks[i]] >= max(targets[i][s] for s in blocks)
                   for i in range(4))

    if not efx(OLD):
        raise ValueError("initial blocks fail EFX0")
    print("PASS: initial EFX0, strict bottom tier for three, monotonicity; strict =", strict)
    count = 0
    for o in product(range(4), repeat=7):
        assignment = [0] * 4
        for owner, block in zip(o, OLD + BONUSES):
            assignment[owner] |= block
        if efx(assignment):
            raise ValueError(f"intact EFX found: {o}")
        count += 1
    print("PASS: all", count, "intact-block placements fail")
    for o in product(range(4), repeat=10):
        assignment = [0]*4
        for i, owner in enumerate(o):
            assignment[owner] |= 1 << i
        if efx(assignment) and all(V[i][assignment[i]]>=V[i][OLD[i]] for i in range(4)):
            print("PASS: split allocation",assignment,"owners",o)
            return
    raise ValueError("failed to find split")


if __name__ == "__main__":
    check()
    check(True)

