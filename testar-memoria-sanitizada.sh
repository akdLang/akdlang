#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cc -std=c11 -O1 -g -fno-omit-frame-pointer -fno-pie -no-pie -fsanitize=address,undefined qa/test-memory-sanitized.c -lgmp -lm -o "$tmp/memory"
ASAN_OPTIONS=detect_leaks=1:halt_on_error=1 UBSAN_OPTIONS=halt_on_error=1 "$tmp/memory"
