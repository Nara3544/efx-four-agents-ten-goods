#!/usr/bin/env python3
"""Negative controls, run via python3 -I -S test_verify.py."""
from importlib.util import spec_from_file_location, module_from_spec
import io, gzip
from pathlib import Path

here = Path(__file__).resolve().parent
spec = spec_from_file_location('standalone_verifier', here/'verify_bonus.py')
verifier = module_from_spec(spec)
spec.loader.exec_module(verifier)
trace = gzip.decompress((here/'bonus1.rup.gz').read_bytes())
lines = trace.splitlines(keepends=True)
def check(data):
    return verifier.replay(1, io.BytesIO(gzip.compress(data)))

if check(trace)['additions'] != 19:
    raise ValueError('positive control failed')
bad = {
    'no final clause': b''.join(lines[:-1]),
    'claimed immediate contradiction': b'0 0\n',
    'unknown variable': b'9999999 0 0\n' + trace,
    'invalid self-reference': b'0 553 0\n',
    'negative reference': b'0 -1 0\n',
    'premature terminator': b'0 0 0\n',
    'satisfied reference': b'0 1 1 0\n',
    'trailing data': trace + b'0 0\n',
}
for kind,data in bad.items():
    try:
        check(data)
    except ValueError:
        pass
    else:
        raise ValueError(f'Accepted: {kind}')
print('PASS: positive control and',len(bad),'corrupted traces.')

