#!/bin/sh
set -eu
# Link the same instrumented runtime as the calling campaign.
obj=$1
shift
dir=$(dirname "$obj")
cc -std=c11 "$@" -fno-pie -no-pie qa/test-fenv.c "$obj" \
  -Wl,--wrap=main,--wrap=fegetexceptflag,--wrap=fesetexceptflag,--wrap=feclearexcept \
  -lgmp -lm -o "$dir/fenv"
for scenario in save restore sample_save sample_clear sample_restore; do
  case "$scenario" in
    save) reason='salvar indicadores numericos' ;;
    restore) reason='restaurar indicadores numericos' ;;
    sample_restore) reason='restaurar underflow' ;;
    *) reason='isolar underflow' ;;
  esac
  rc=0
  "$dir/fenv" "$scenario" >"$dir/out" 2>"$dir/err" || rc=$?
  if [ "$rc" -ne 2 ] || [ -s "$dir/out" ] || [ "$(cat "$dir/err")" != "Akade runtime: AKSOLVER/AKFLUX: falha ao $reason" ]; then
    cat "$dir/err" >&2
    exit 1
  fi
  echo "PASS UF215 fenv $scenario"
done
