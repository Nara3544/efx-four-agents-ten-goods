#!/usr/bin/env python3
"""Independently verify the given RUP traces. Python 3.10+, stdlib only."""
import gzip
from itertools import combinations, permutations, product
from pathlib import Path
import sys, time


def require(test, reason):
    if not test:
        raise ValueError(reason)


def theory(k):
    """Every counterexample to the four-agent extension theorem satisfies this CNF."""
    require(1 <= k <= 4, "k must be 1..4")
    # Options are labelled (base bundle, set of new items). A comparison is
    # unchanged if both options discard the same bonuses; if the base is
    # common to the two options it may be renamed to 0.
    items = range(k)
    agents = range(4)
    ids = {}

    def beats(i, u, v):
        if u == v:
            return -1   # strict preference of a label over itself is false
        a, b = u[0], v[0]
        if a == b:
            a = b = 0
        common = u[1] & v[1]
        l, r = (a, u[1] - common), (b, v[1] - common)
        key = (i, *sorted([l, r]))
        if key not in ids:
            ids[key] = len(ids) + 2
        return ids[key] if l < r else -ids[key]

    yield (1,)
    for i in agents:
        # For the three ordinary observers we may topologically order the
        # old strict envy graph. The exceptional observer's row is unrestricted.
        if i < 3:
            for j in range(i):
                yield (beats(i, (i, 0), (j, 0)),)
        for g in items:
            yield (beats(i, (0, 1 << g), (0, 0)),)
        # Give the new items their descending order for observer 0.
        if i == 0:
            for g in range(k - 1):
                yield (beats(i, (0, 1 << g), (0, 1 << (g+1))),)
        # For every triangle of distinct options, prohibit both directed cycles.
        for x, y, z in combinations(product(agents, range(1 << k)), 3):
            ab, bc, ca = beats(i, x, y), beats(i, y, z), beats(i, z, x)
            yield (ab, bc, ca)
            yield (-ab, -bc, -ca)

    # Every permutation of the four base bundles, every assignment of new goods.
    for p in permutations(agents):
        for dest in product(agents, repeat=k):
            masks = [0, 0, 0, 0]
            for g, j in enumerate(dest):
                masks[j] |= 1 << g
            options = list(zip(p, masks))
            bad = set()
            for i in agents:
                bad.add(beats(i, (i, 0), options[i]))  # utility decreases
            for i in range(3):
                for g, j in enumerate(dest):
                    if i != j:
                        bad.add(beats(i, (p[j], masks[j] - (1 << g)), options[i]))
            for j in range(3):
                if masks[j]:
                    bad.add(beats(3, options[j], options[3]))  # strong exception test
            yield tuple(sorted(bad))


def replay(k, path):
    # Each inference claims C by giving earlier clauses that yield a unit
    # conflict under the assumption that every literal in C is false.
    db = [None] + list(theory(k))
    base = len(db) - 1
    max_var = max(abs(lit) for c in db[1:] for lit in c)
    done = False
    with gzip.open(path, 'rt', encoding='ascii') as proof:
        for line, raw in enumerate(proof, 1):
            require(not done, "trailing proof data")
            row = list(map(int, raw.split()))
            require(row.count(0)==2 and row[-1]==0, "bad row delimiters")
            pivot = row.index(0)
            c = tuple(row[:pivot])
            hints = row[pivot+1:-1]
            require(all(0 < abs(x) <= max_var for x in c), "bad literal")
            # A set of signed literals already forced true.
            facts = {-x for x in c}
            contradiction = any(x in facts for x in c)
            for h in hints:
                require(not contradiction, "unused hints")
                require(0 < h < len(db), "out-of-range clause reference")
                clause = db[h]
                unit = None
                for x in clause:
                    require(x not in facts, "hint clause is already satisfied")
                    if -x not in facts:
                        require(unit is None or unit==x, "hint clause is not unit")
                        unit = x
                if unit is None:
                    contradiction = True
                else:
                    facts.add(unit)
            require(contradiction, f"no conflict at line {line}")
            db.append(c)
            done = not c
    require(done, "no empty clause proved")
    return {"variables": max_var, "axioms": base, "additions": len(db)-1-base}


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    for k in ([int(sys.argv[1])] if len(sys.argv)>1 else range(1,5)):
        t = time.time()
        print("PASS", k, replay(k, here / f"bonus{k}.rup.gz"), round(time.time()-t,2), flush=True)

