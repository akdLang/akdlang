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
  if [ "$rc" -ne 2 ] || [ -s "$dir/out" ] || [ "$(cat "$dir/err")" != "akdLang runtime: AKSOLVER/AKFLUX: falha ao $reason" ]; then
    cat "$dir/err" >&2
    exit 1
  fi
  echo "PASS UF215 fenv $scenario"
done
cc -std=c11 "$@" -fno-pie -no-pie qa/test-provenance.c "$obj" \
  -Wl,--wrap=main -lgmp -lm -o "$dir/provenance"
rc=0
"$dir/provenance" legacy >"$dir/out" 2>"$dir/err" || rc=$?
test "$rc" = 2 && test ! -s "$dir/out" && test "$(cat "$dir/err")" = 'akdLang runtime: AKSOLVER: underflow na AKFLUX (ABI sem metadados)' || { cat "$dir/err"; exit 1; }
echo "PASS UF221 legacy C underflow"
"$dir/provenance" maps
echo "PASS UF221 map ownership and signed zero"
cc -std=c11 "$@" -fno-pie -no-pie qa/test-origin.c "$obj" \
  -Wl,--wrap=main -lgmp -lm -o "$dir/origin"
rc=0
"$dir/origin" >"$dir/out" 2>"$dir/err" || rc=$?
test "$rc" = 2 && test ! -s "$dir/out" && test "$(cat "$dir/err")" = 'akdLang runtime: AKSOLVER: underflow na AKFLUX (ABI sem metadados)' || { cat "$dir/err"; exit 1; }
echo "PASS UF227 opaque nonzero sample"
cc -std=c11 "$@" -fno-pie -no-pie qa/test-origin-flags.c "$obj" \
  -Wl,--wrap=main,--wrap=fegetexceptflag,--wrap=fesetexceptflag,--wrap=feclearexcept \
  -lgmp -lm -o "$dir/origin-flags"
"$dir/origin-flags" isolation
echo "PASS UF228 isolation"
for scenario in save clear restore nested unscoped; do
  rc=0
  "$dir/origin-flags" "$scenario" >"$dir/out" 2>"$dir/err" || rc=$?
  case "$scenario" in
    nested) reason='AKFLUX: falha ao isolar underflow' ;;
    unscoped) reason='AKSOLVER: callback sem contexto' ;;
    restore) reason='AKSOLVER: falha ao restaurar underflow da operacao' ;;
    *) reason='AKSOLVER: falha ao isolar underflow da operacao' ;;
  esac
  if [ "$rc" -ne 2 ] || [ -s "$dir/out" ] || [ "$(cat "$dir/err")" != "akdLang runtime: $reason" ]; then
    cat "$dir/err" >&2
    exit 1
  fi
  echo "PASS UF228 $scenario"
done
