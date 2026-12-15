#!/usr/bin/env python3
"""Generate and verify all nine multiplicities; no precomputed files needed.

Run python run_four.py --out certificates (requires NumPy only to generate).
Use --jobs 2, for example, if sufficient RAM is available.
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
CASES=("3322","3331","4222","4321","4411","5221","5311","6211","7111")


def build(job):
    case,out=job
    path=out/(case+".bin")
    subprocess.run([sys.executable,str(ROOT/"build_four.py"),*case,"--out",str(path)],
                   check=True)
    print(case,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path,default=Path("certificates"))
    parser.add_argument("--jobs",type=int,default=1)
    args=parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)
    with ProcessPoolExecutor(max_workers=args.jobs) as pool:
        list(pool.map(build,[(case,args.out) for case in CASES]))
    subprocess.run([sys.executable,str(ROOT/"verify_four.py"),str(args.out)],
                   check=True)
    print("PASS: all nine four-type multiplicities")


if __name__=="__main__":
    main()
