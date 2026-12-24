#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -f "$tmp/bench"; rmdir "$tmp"' EXIT
cc -std=c11 -O2 -static -fno-pie -no-pie qa/benchmark-newton-system.c -lgmp -lm -o "$tmp/bench"
echo 'n,raiz,amostra,total_us,avaliacoes_us,jacobiana_exclusiva_us,linear_us,atualizacoes,avaliacoes,jacobianas,resolucoes,erro_abs,erro_rel,pico_gc_bytes,workspace_bytes,pico_rss_KiB,residuos'
for n in 1 2 3 4 10 30 60 90; do
 for regime in 0 1; do
  "$tmp/bench" "$n" "$regime"
 done
done
