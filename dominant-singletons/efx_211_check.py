#!/usr/bin/env python3
"""Local exact arithmetic replay for the 2+1+1 pair-dominance proof.
Requires Python 3 and libz3.so.4. No z3 Python package needed.
Not a mechanization of the external theorem or of the whole existence proof.
"""
from collections import Counter
from ctypes import CDLL, c_char_p, c_void_p
from itertools import combinations, product

z3 = CDLL("libz3.so.4")
def api(name, args, result):
    fn = getattr(z3, "Z3_" + name)
    fn.argtypes, fn.restype = args, result
    return fn

ptr = c_void_p
cfg = api("mk_config", [], ptr)()
ctx = api("mk_context", [ptr], ptr)(cfg)
api("del_config", [ptr], None)(cfg)
run_smt = api("eval_smtlib2_string", [ptr, c_char_p], c_char_p)
print("Z3", api("get_full_version", [], c_char_p)().decode())

def smt(cmd):
    return run_smt(ctx, cmd.encode()).decode().strip().split()

def all_of(terms):
    terms = list(terms)
    return "(and " + " ".join(terms) + ")" if terms else "true"
def gt(a,b): return f"(> {a} {b})"
def ge(a,b): return f"(>= {a} {b})"
def eq(a,b): return f"(= {a} {b})"
def neg(a): return f"(not {a})"
def val(i, H):
    if not H: return "0"
    if len(H) == 1: return i+H
    return "(+ " + " ".join(i+g for g in H) + ")"
def trims(H): return [H[:k]+H[k+1:] for k in range(len(H))]
def covers(i,H,G): return all_of(ge(val(i,H),val(i,R)) for R in trims(G))
def efx(blocks):
    if len(blocks) != 4 or not all(blocks) or sorted("".join(blocks)) != sorted(M):
        raise ValueError("not a complete nonempty allocation")
    return all_of(covers(i,H,G) for i,H in zip(rows,blocks) for G in blocks if G!=H)

rows, tops, F = "ABCD", "xxyz", "abcdefg"
N, M = "yz"+F, "xyz"+F
symbols = [i+g for i in rows for g in M] + ["eps"]
smt("(set-logic QF_LRA)\n" + "\n".join(f"(declare-const {v} Real)" for v in symbols))
smt("(assert " + all_of(ge(v,0) for v in symbols) + ")")
counts, feasible = Counter(), Counter()
def verify(name, hypotheses, claim, detail=""):
    result = smt(f"(push 1)(assert {all_of(hypotheses)})(check-sat)"
                 f"(assert {neg(claim)})(check-sat)(pop 1)")
    if result not in (["sat","unsat"],["unsat","unsat"]):
        raise RuntimeError((name, detail, result))
    counts[name] += 1
    feasible[name] += int(result[0]=="sat")

# Step 1: all positive cardinalities for the three sides, up to residuum relabelling.
# Neither residual caps nor the favorite status of x are used in these tests.
env_base = [eq(i+"x",1) for i in "AB"]
for s in range(1,8):
    for h in range(1,9-s):
        S,Y,Z = N[:s],N[s:s+h],N[s+h:]
        wd = "(ite " + ge(val("A",S),val("B",S)) + " " + val("A",S) + " " + val("B",S) + ")"
        env = env_base + [covers("C",Y,Z),covers("D",Z,Y),covers("C",Y,S),covers("D",Z,S)]
        env += [ge(wd,val(i,R)) for i in "AB" for G in (Y,Z) for R in trims(G)]
        verify("envelope-low", env+[ge(1,wd),eq(wd,val("A",S))],efx([S,"x",Y,Z]))
        for t in range(1,s+1):
            T = S[:t]  # relabel inside S; A is any witnessing X row on T
            high = env+[gt(val("A",T),1)] + [ge(1,val(i,R)) for R in trims(T) for i in "AB"]
            verify("envelope-high",high,all_of([gt(wd,1),covers("B","x",T),
                   covers("C",Y,T),covers("D",Z,T)]))
            # If neither all-spares append works, each row has a cut at its old floor.
            L = S[t:]
            if L:
                fail = [neg(all_of([covers("C",Y+L,Z),covers("D",Z,Y+L)])),
                        neg(all_of([covers("C",Y,Z+L),covers("D",Z+L,Y)]))]
                verify("extension-cuts",[covers("C",Y,Z),covers("D",Z,Y)]+fail,
                       all_of([gt(val("D",Y+L),val("D",Z)),gt(val("C",Z+L),val("C",Y))]))

def caps(strict):
    H = [eq(i+g,1) for i,g in zip(rows,tops)]
    for i,g in zip(rows,tops):
        H += [(gt if strict else ge)(1,val(i,a+b)) for a,b in combinations(M.replace(g,""),2)]
    return H

weak, strong = caps(False),caps(True)
# No positivity beyond nonnegativity is needed for checking the exhibited allocations.
verify("early-X-triple",weak+[gt(val("A","abc"),1)],efx(["abc","xd","yef","zg"]))
for k in (1,2):
    verify("size-floor",weak,ge(1,val("A",N[:k])))
no_F = [ge(1,val(i,"".join(R))) for i in "AB" for R in combinations(F,3)]
# T and U are >1 for some X row, hence size at least 3; T+U+Z+{p}=9.
# Generate ALL placements of y,z in these four parts, up to permutations of F.
for t,u in product((3,4),repeat=2):
    if t+u > 7: continue
    sizes = [t,u,8-t-u,1]
    for iy,iz in product(range(4),repeat=2):
        parts = [("y" if k==iy else "") + ("z" if k==iz else "") for k in range(4)]
        if any(len(H)>m for H,m in zip(parts,sizes)): continue
        rest=F
        for k,m in enumerate(sizes):
            n=m-len(parts[k])
            parts[k] += rest[:n]
            rest=rest[n:]
        T,U,Z,p=parts
        Y=U+p
        base = strong+no_F+[gt(val("A",T),1),covers("B","x",T),
                 covers("C",Y,T),covers("D",Z,T),covers("C",Y,Z),covers("D",Z,Y)]
        P,R = (T,U) if t==3 else (U,T)
        good = (Z=="z" and "y" in P and len(P)==3 and len(R)==4 and set(R)<=set(F) and p in F)
        claim = all_of([covers(i,g,R) for i,g in zip("ABD","xxz")]) if good else "false"
        for i,H in zip("AB",[T,"x"]):
            verify("state-reduction",base+[gt(val(i,U),val(i,H))],claim,(T,U,Z,p,i))

# For each final allocation, rename its X recipient A. No need for distinct X claimants.
P,R,p="yab","cdef","g"
ready = weak+no_F+[covers("D","z",R)]
verify("C-takes-R",ready+[gt(val("A",P),1),covers("C",R,P)],efx([P,"x"+p,R,"z"]))
verify("C-takes-ya",ready+[gt(val("A",R),1),neg(covers("C",R,P)),ge("Ca","Cb")],
       efx([R,"x"+p,"ya","zb"]))
verify("outer-perturbation",[ge("Ax",val("A","ab")),gt("eps",0)],
       gt("(+ Ax (* 3 eps))","(+ Aa Ab (* 2 eps))"))

print("branch: obligations / feasible antecedents")
for name in counts: print(name,counts[name],feasible[name])
print("total",sum(counts.values()),sum(feasible.values()))
api("del_context",[ptr],None)(ctx)
