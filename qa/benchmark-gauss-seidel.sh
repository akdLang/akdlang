#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -f "$tmp/bench"; rmdir "$tmp"' EXIT
cc -std=c11 -O2 -static -fno-pie -no-pie qa/benchmark-jacobi.c -lgmp -lm -o "$tmp/bench"
echo 'n,regime,metodo,amostra,us,atualizacoes,erro_abs,erro_rel,residuo_abs,residuo_rel,pico_gc_bytes,scratch_iterativo_bytes,pico_rss_KiB'
for n in 10 30 60 90; do
 for regime in 0 1; do
  for method in 0 1 2 3 4 5; do
   "$tmp/bench" "$n" "$regime" "$method"
  done
 done
done
