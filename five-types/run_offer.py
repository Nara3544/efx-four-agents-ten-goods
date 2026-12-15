#!/usr/bin/env python3
"""Generate and check OFFR certificates for three additive rows on five types.

Default: all seven cases, sequentially, temporary directory.
--smoke: only 22222 with additional deliberate-corruption checks.
--out PATH: retain generated .bin files in a new directory.
--verify-only PATH: use prebuilt files; never compiles the builder.
Build dependencies: a C++20 compiler (default g++) and Python 3.10+.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
from pathlib import Path
import subprocess
import tempfile
import time


HERE = Path(__file__).resolve().parent
CASES = ("22222", "61111", "52111", "43111", "33211", "42211", "32221")


def digest(file):
    h = hashlib.sha256()
    with file.open("rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def damaged_files(verifier, source, folder):
    data = source.read_bytes()
    if len(data) < 30 or data[:4] != b"OFFR":
        raise ValueError("not a valid smoke-test file")
    bad = folder / "damaged.bin"
    attempts = {
        "header": b"!" + data[1:],
        "invalid count": data[:5] + b"\x00" + data[6:],
        "prefix": data[:10] + b"\x00" + data[11:],
        "invalid cut row": data[:11] + b"\xff\x03" + data[13:],
        "out-of-range normal": data[:11] + b"\xff\x00\x00" + data[14:],
        "non-proper cut": data[:11] + b"\xff\x00" + bytes([17]*5) + data[18:],
        "missing goods": data[:11] + bytes([0,1,0]) + bytes(20) + data[34:],
        "all goods to one": data[:11] + bytes([0,1,0]) + bytes([2]*5 + [0]*15) + data[34:],
        "zero plans": data[:11] + bytes([0,0,0]) + data[14:],
        "truncated": data[:-1],
        "trailing": data + b"\x01",
    }
    for kind, corrupt in attempts.items():
        bad.write_bytes(corrupt)
        r = subprocess.run([verifier, bad], capture_output=True)
        if r.returncode != 1 or not r.stderr.startswith(b"FAIL:"):
            raise RuntimeError(f"expected rejection: {kind}")
    print(f"PASS {len(attempts)} deliberate corruptions rejected")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    p = parser.add_mutually_exclusive_group()
    p.add_argument("--out", type=Path)
    p.add_argument("--verify-only", type=Path)
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--jobs", type=int, default=1, choices=range(1, 8))
    parser.add_argument("--cxx", default="g++")
    args = parser.parse_args()
    start = time.monotonic()
    cases = CASES[:1] if args.smoke else CASES
    with tempfile.TemporaryDirectory(prefix="offr-") as t:
        tmp = Path(t)

        def compile_one(name):
            binary = tmp / name
            subprocess.run([args.cxx, "-std=c++20", "-O3",
                            HERE / (name + ".cpp"), "-o", binary], check=True)
            return binary

        verifier = compile_one("verify_offer")
        if args.verify_only is not None:
            folder = args.verify_only.resolve()
            if not folder.is_dir():
                raise ValueError("--verify-only expects a directory")
        else:
            folder = (args.out or tmp / "certificates").resolve()
            folder.mkdir(parents=True, exist_ok=False)
            builder = compile_one("build_offer")

            def generate(label):
                file = folder / (label + ".bin")
                print("Building", label, flush=True)
                with (tmp / (label + ".log")).open("w") as log:
                    subprocess.run([builder, label, "3", file], stderr=log, check=True)
                print("Built", label, "bytes=", file.stat().st_size, flush=True)

            with ThreadPoolExecutor(max_workers=args.jobs) as pool:
                list(pool.map(generate, cases))

        for label in cases:
            file = folder / (label + ".bin")
            if args.smoke and file.read_bytes()[:11] != b"OFFR" + bytes([5]+[2]*5 + [3]):
                raise ValueError("expected the prefix-3 smoke example")
            print(digest(file), file.name, flush=True)

        if args.smoke:
            example = folder / "22222.bin"
            subprocess.run([verifier, example], check=True)
            damaged_files(verifier, example, tmp)
            print("Smoke run only; not the all-case claim.")
        else:
            subprocess.run([verifier, folder], check=True)
        print("Elapsed seconds:", round(time.monotonic() - start, 1))


if __name__ == "__main__":
    main()
