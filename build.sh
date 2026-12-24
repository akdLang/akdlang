#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cc -std=c11 -O2 -static -fno-pie -no-pie runtime.c -lgmp -lm -o "$tmp/runtime" & static=$!
# Programs that use a compiled library need a dynamic loader. GMP stays inside.
cc -std=c11 -O2 -fno-pie -no-pie runtime_native.c -l:libgmp.a -lm -ldl -o "$tmp/runtime-native"
wait "$static"
python3 embutir-runtime.py "$tmp/runtime" "$tmp/runtime-native" > "$tmp/runtime_blob.h"
c++ -std=c++17 -O2 -static -s -I"$tmp" akdlangc.cpp -o akdlangc
