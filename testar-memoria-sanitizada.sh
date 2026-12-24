#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cc -std=c11 -O1 -g -fno-omit-frame-pointer -fno-pie -no-pie -fsanitize=address,undefined qa/test-memory-sanitized.c -lgmp -lm -o "$tmp/memory"
ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 "$tmp/memory"
cc -std=c11 -O1 -g -fno-omit-frame-pointer -fno-pie -fsanitize=address,undefined -c runtime.c -o "$tmp/fenv-runtime.o"
ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 ./qa/test-fenv.sh "$tmp/fenv-runtime.o" -fsanitize=address,undefined
cc -std=c11 -O1 -g -fno-omit-frame-pointer -fno-pie -no-pie -fsanitize=address,undefined qa/test-libraries-sanitized.c -lgmp -lm -ldl -o "$tmp/libraries"
(mkdir "$tmp/files"; cd "$tmp/files"; ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 ../libraries)
