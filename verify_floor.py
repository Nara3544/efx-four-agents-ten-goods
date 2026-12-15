#!/usr/bin/env python3
"""Constructive verification for the four-agent residual-floor theorem.

Python 3.10+, stdlib only. Exact integer/fraction input recommended.
The mathematical proof is FLOOR.md; finite tests are additional corroboration.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product
from random import Random

N = tuple(range(4))
M = tuple(range(10))
C10 = tuple(combinations(M, 6))
R = tuple(range(6))
TRIPLES = tuple(combinations(R, 3))
REST = tuple(tuple(g for g in R if g not in t) for t in TRIPLES)
TIDX = {t: k for k, t in enumerate(TRIPLES)}
WORDS = tuple(sorted(set(permutations((0,0,1,1,2,2)))))


def require(truth, detail):
    if not truth:
        raise RuntimeError(str(detail))


def check(rows, bundles):
    """Independent test: completeness and every literal deletion inequality."""
    require(len(rows) == len(bundles), "agent count")
    require(sorted(g for b in bundles for g in b) == list(range(len(rows[0]))),
            ("not a partition", bundles))
    for i, row in enumerate(rows):
        own = sum(row[g] for g in bundles[i])
        for j, block in enumerate(bundles):
            if j == i:
                continue
            for omitted in block:
                require(own >= sum(row[h] for h in block if h != omitted),
                        ("EFX0 failure", rows, bundles, i, j, omitted))


def residual_floor(row):
    f, e, d, c, b, a = sorted(row)[:6]
    return min(max(d+e+f, a+b), max(b+e+f, a+c), max(a+e+f, b+c),
               max(b+c+f, a+d), max(b+c+d, a+e))


def passes(row):
    return min(row) >= 0 and max(row) <= min(residual_floor(row), sum(sorted(row)[:4]))


def solve(rows):
    """Returns (bundles, starting branch, finishing branch)."""
    if len(rows) != 4 or any(len(r) != 10 or not passes(r) for r in rows):
        raise ValueError("Requires four nonnegative rows over ten goods passing FLOOR.md")
    order = [tuple(sorted(M, key=lambda g: (-r[g], g))) for r in rows]
    A = [max(r) for r in rows]

    def greedy(word):
        left = set(M)
        d = {}
        for p in word:
            g = next(g for g in order[p] if g in left)
            d[p] = d.get(p, ()) + (g,)
            left.remove(g)
        if any(sum(rows[p][g] for g in t) < A[p] for p, t in d.items()):
            return None
        return d, tuple(sorted(left))

    def split(picks, left):
        i, j = (p for p in N if p not in picks)
        for t in combinations(left, 3):
            u = tuple(g for g in left if g not in t)
            if all(sum(rows[p][g] for g in own) >=
                   sum(sorted(rows[p][g] for g in other)[1:])
                   for p, own, other in ((i, t, u), (j, u, t))):
                d = {**picks, i: t, j: u}
                return tuple(d[p] for p in N)
        return None

    x = [o[0] for o in order]
    # Two different favorites, or one common favorite and a safe second picker.
    # These tests already cover every case; serial starts are optional.
    if len(set(x)) >= 2:
        i, j = next((i,j) for i,j in combinations(N, 2) if x[i] != x[j])
        start = (i, j, i, j)
        kind = "distinct"
    else:
        x = x[0]
        j = next((p for p in N if sum(rows[p][g] for g in order[p][1:3]) >= A[p]), None)
        if j is None:
            rest = tuple(g for g in M if g != x)
            return ((x,), rest[:3], rest[3:6], rest[6:]), "singleton", "singleton"
        i = (j + 1) % 4
        start = (i, j, j, i)
        kind = "common"
    d, left = greedy(start)
    bundles = split(d, left)
    if bundles is not None:
        return bundles, kind, "triples"

    k, l = (p for p in N if p not in d)
    people = (i, j, k)
    chosen = None
    for indices in WORDS:
        word = tuple(people[q] for q in indices)
        trial = greedy(word)
        if trial is None:
            continue
        picked, Q = trial
        score = tuple(sorted(rows[l][g] for g in Q))
        if chosen is None or score < chosen[0]:
            chosen = (score, word, picked, Q)
    require(chosen is not None, ("no safe expansion", rows, start))
    score, word, picked, Q = chosen
    for p in people:
        replay = greedy(tuple(q for q in word if q != p))
        require(replay is not None and set(Q) <= set(replay[1]), ("bad deletion", rows, word))
        bundles = split(*replay)
        if bundles is not None:
            return bundles, kind, "replay"
    picked[l] = Q
    return tuple(picked[p] for p in N), kind, "four"


def classify(r):
    a, b, c, d, e, f = r
    return ("D" if a + e > b + c + d else "M" if b + c > a + d + e else
            "H" if b + c > a + e + f and a + d > b + c + e else "flex")


def mask(row):
    return sum(1 << k for k, (t, u) in enumerate(zip(TRIPLES, REST))
               if sum(row[i] for i in t) >= max(row[i] + row[j]
                  for i, j in combinations(u, 2)))


def verify_lemma(limit=14):
    """All sorted rows of six integers in [0,limit], with no restriction on range."""
    signatures = {"D": (10, 4, 4, 4, 4, 4), "M": (7, 7, 7, 3, 3, 3),
                  "H": (9, 5, 5, 5, 3, 3)}
    counts = Counter()
    for z in combinations_with_replacement(range(limit + 1), 6):
        r = z[::-1]
        k = classify(r)
        counts[k] += 1
        valids = mask(r)
        require(valids.bit_count() >= 10, r)
        if valids.bit_count() > 10:
            require(k == "flex", r)
        else:
            sig = tuple(sum(1 for h, t in enumerate(TRIPLES) if (valids >> h) & 1 and j in t)
                        for j in R)
            require(signatures.get(k) == sig, (r, k, sig))
    require(set(counts) == {"D", "M", "H", "flex"}, counts)
    print("Sorted residual rows:", sum(counts.values()), dict(sorted(counts.items())))


def verify_floor(limit=6):
    # Compute F directly on every six-subset value-pattern, testing the
    # five-check formula and the reduction to the bottom six simultaneously.
    direct = {}
    for r in combinations_with_replacement(range(limit + 1), 6):
        direct[r] = min(max(sum(r[i] for i in t),
                            max(r[i] + r[j] for i, j in combinations(u, 2)))
                        for t, u in zip(TRIPLES, REST))
    count = 0
    for row in combinations_with_replacement(range(limit + 1), 10):
        bound = min(direct[s] for s in combinations(row, 6))
        require(bound == residual_floor(row), ("bad formula", row, bound))
        count += 1
    print("Direct five-term floor test:", count, "10-vectors;", count * len(C10), "subsets")


def verify_two_rows():
    """Check all pairs of labeled feasible-family masks; rows inducing the same
    family may be grouped exactly for testing whether a split exists."""
    options = {}
    cnt = 0
    for r in product(range(4), repeat=6):
        cnt += 1
        m = mask(r)
        options.setdefault(m, r)
    blocked = 0
    for m, r in options.items():
        opposite = sum(1 << TIDX[REST[k]] for k in range(20) if m >> k & 1)
        for n, s in options.items():
            if not (opposite & n):
                blocked += 1
                require(m == n and n.bit_count() == 10, (r, s))
    print("Labeled residual pairs represented:", cnt**2, "mask pairs:",
          len(options)**2, "blocked mask pairs:", blocked)


def verify_full(trials=16000, seed=17):
    rng = Random(seed)
    custom = [
        (0,) * 10,
        (3,) + (1,) * 9,
        (3, 2) + (1,) * 8,
        (3,) * 5 + (1,) * 5,
        (3,) * 7 + (1,) * 3,
        (3,) * 4 + (2,) * 4 + (1, 0),
        (2,) * 8 + (1, 0),
        (3,) * 8 + (0, 0),
        (4,) * 6 + (1,) * 4,
        (4,) * 5 + (1,) * 5,
        (10,) * 5 + (8, 7, 7, 2, 0),
    ]
    cases = [[r] * 4 for r in custom if passes(r)]
    cases.append([(3, 2) + (1,) * 8, (2, 3) + (1,) * 8] * 2)
    cases.append([(3, 1) + (1,) * 8, (1, 3) + (1,) * 8] * 2)
    grid = [tuple(z[::-1]) for z in combinations_with_replacement(range(8), 10) if passes(z)]
    strict_grid = [z for z in grid if z[0] > sum(z[-3:])]
    for count in range(trials):
        rows = []
        if count % 3 == 0:
            rows = [tuple(rng.randrange(10, 31) for _ in M) for _ in N]
        elif count % 3 == 1:
            rows = [tuple(rng.sample(rng.choice(strict_grid), 10)) for _ in N]
        else:
            z = rng.choice(grid)
            for i in N:
                tmp = list(z)
                for _ in range(rng.randrange(3)):
                    a, b = rng.sample(M, 2)
                    tmp[a], tmp[b] = tmp[b], tmp[a]
                rows.append(tuple(tmp))
        cases.append(rows)
    counts = Counter()
    for rows in cases:
        bundles, start, end = solve(rows)
        check(rows, bundles)
        counts[start, end] += 1
    print("Complete 4x10 allocations:", sum(counts.values()), dict(sorted(counts.items())))
    require(set(end for start, end in counts) == {"triples", "replay", "four", "singleton"}, counts)


if __name__ == "__main__":
    verify_lemma()
    verify_floor()
    verify_two_rows()
    verify_full()

