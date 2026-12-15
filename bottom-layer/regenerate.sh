#!/usr/bin/env bash
# Run from the directory containing this file. Use a fresh directory;
# generated proof files are overwritten. g++ and GNU gzip are expected.
set -euo pipefail
cd "$(dirname "$0")"
py="${PYTHON:-.venv/bin/python}"
"${CXX:-g++}" -O3 -std=c++17 trim.cpp -o trim
if [[ "$#" == 0 ]]; then set -- 1 2 3 4; fi
for k in "$@"; do
    case "$k" in 1|2|3|4) ;; *) echo 'Expected k=1,2,3,4.' >&2; exit 1 ;; esac
    "$py" bonus.py "$k"
    "$py" feed.py "$k" | ./trim | gzip -n -c > "bonus${k}.rup.gz.tmp"
    mv "bonus${k}.rup.gz.tmp" "bonus${k}.rup.gz"
    "$py" -I -S verify_bonus.py "$k"
done

