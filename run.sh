#!/bin/sh
set -e
cd "$(dirname "$0")"
PYTHON="${PYTHON:-python3}"
mkdir -p build
"$PYTHON" -m unittest
for name in vector_small:1000-2006 vector_hex:1100-2106 \
    vector_mixed:1200-2206; do
    file="${name%:*}"
    "$PYTHON" -m src.assembler "examples/$file.csv" "build/$file.bin"
    "$PYTHON" -m src.interpreter "build/$file.bin" \
        "build/$file.xml" "${name#*:}"
done
