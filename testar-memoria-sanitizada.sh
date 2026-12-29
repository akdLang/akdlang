#!/bin/sh
set -eu
cd "$(dirname "$0")"
export AKDLANG_LANG=C # the tests check the reference texts
python3 qa/check-native-deps.py
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cc -std=c11 -O1 -g -fno-omit-frame-pointer -fno-pie -no-pie -fsanitize=address,undefined qa/test-memory-sanitized.c -lgmp -lm -o "$tmp/memory"
ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 "$tmp/memory"
cc -std=c11 -O1 -g -fno-omit-frame-pointer -fno-pie -fsanitize=address,undefined -c runtime.c -o "$tmp/fenv-runtime.o"
ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 ./qa/test-fenv.sh "$tmp/fenv-runtime.o" -fsanitize=address,undefined
cc -std=c11 -O1 -g -fno-omit-frame-pointer -fno-pie -no-pie -fsanitize=address,undefined qa/test-libraries-sanitized.c -lgmp -lm -ldl -o "$tmp/libraries"
(mkdir "$tmp/files"; cd "$tmp/files"; ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 ../libraries)
# Simulated failures. They end the process halfway, so leaks are not counted here.
mkdir "$tmp/failures"
# Fortified calls have other names, and the harnesses would not replace them.
san='-O1 -g -U_FORTIFY_SOURCE -fno-omit-frame-pointer -fsanitize=address,undefined'
cc -std=c11 $san -fno-pie -c runtime.c -o "$tmp/failures/runtime.o" & a=$!
cc -std=c11 $san -fno-pie -c runtime_native.c -o "$tmp/failures/runtime_native.o" & b=$!
(
  cc -std=c11 -static -fno-pie -no-pie runtime.c -lgmp -lm -o "$tmp/failures/runtime"
  cc -std=c11 -fno-pie -no-pie runtime_native.c -l:libgmp.a -lm -ldl -o "$tmp/failures/runtime-native"
  python3 embutir-runtime.py "$tmp/failures/runtime" "$tmp/failures/runtime-native" > "$tmp/failures/runtime_blob.h"
  # Without optimization, which takes minutes here.
  c++ -std=c++17 $san -O0 -I"$tmp/failures" -c akdlangc.cpp -o "$tmp/failures/akdlangc.o"
) & c=$!
wait $a; wait $b; wait $c
ASAN_OPTIONS=detect_leaks=0:halt_on_error=1:allocator_may_return_null=1 UBSAN_OPTIONS=halt_on_error=1 ./qa/test-falhas.sh "$tmp/failures" $san
