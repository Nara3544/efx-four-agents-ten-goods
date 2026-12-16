#!/usr/bin/env python3
"""Negative replay tests for the independent six-good proof kernel."""
from efx_six_good_noenvy_kernel import F, Replay, ZERO, fm_unsat

# Optional independent sanity tests for false certificates; use the same exact kernel.
def must_reject(ex,label):
    try:
        Replay(ex).run()
    except (ValueError,TypeError,ZeroDivisionError):
        print('REJECT',label)
        return
    raise RuntimeError('false proof accepted: '+label)
must_reject([['false',[]],['asserted',[0]]],'invented asserted leaf')
must_reject([['false',[]],['hypothesis',[0]]],'undischarged false')
must_reject([['false',[]],['th-lemma',[0]]],'false local arithmetic lemma')
must_reject([['false',[]],['axiom',[0]]],'unknown proof node')
must_reject([['not',[0]]],'cyclic dependency')
must_reject([['number',['0']],['not',[0]]],'ill-typed AST')
must_reject([['variable',[24]]],'undeclared variable')
must_reject([['variable',[1]],['variable',[0]],['*',[0,1]]],'nonlinear arithmetic')
v=list(ZERO);v[0]=F(1);v=tuple(v);mv=tuple(-q for q in v)
assert not fm_unsat(((False,v),(False,mv))) # x=0 feasible
assert fm_unsat(((False,v),(True,mv)))      # x>=0 and x<0 infeasible
assert fm_unsat(((True,v),(False,mv)))      # x>0 and x<=0 infeasible
assert fm_unsat(((True,v),(True,mv)))       # x>0 and x<0 infeasible
print('PASS strict boundaries and adversarial malformed traces')
