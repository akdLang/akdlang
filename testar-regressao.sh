#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LC_ALL=C # Numeric checks expect a decimal point.
export AKDLANG_LANG=C # the tests check the reference texts
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for nome in primos calculo fatorial controle decimal ramificacao; do
    fonte="examples/$nome.akdl"
    if [ ! -f "$fonte" ]; then fonte="tests/$nome.akdl"; fi
    "${AKDLANG_COMPILER:-./akdlangc}" "$fonte" -o "$tmp/$nome"
    "$tmp/$nome" > "$tmp/$nome.txt"
    diff -u "tests/$nome.txt" "$tmp/$nome.txt"
    printf 'PASS: %s\n' "$nome"
done
for par in 'invalido:variavel nao declarada' 'erro_modulo:operador % requer Int'; do
    nome=${par%%:*}; msg=${par#*:}
    if "${AKDLANG_COMPILER:-./akdlangc}" "tests/$nome.akdl" -o "$tmp/$nome" 2> "$tmp/erro"; then
        echo "FAIL: $nome aceito" >&2; exit 1
    fi
    grep -Fq "$msg" "$tmp/erro"
    test ! -e "$tmp/$nome"
    echo "PASS: rejeicao $nome"
done
"${AKDLANG_COMPILER:-./akdlangc}" tests/entrada.akdl -o "$tmp/entrada"
printf '2 3.5 4.25\n' | "$tmp/entrada" > "$tmp/entrada.txt"
diff -u tests/entrada.txt "$tmp/entrada.txt"
echo 'PASS: entrada numerica'
if printf 'abc\n' | "$tmp/entrada" > /dev/null 2> "$tmp/erro"; then exit 1; else test "$?" -eq 2; fi
grep -q 'entrada Int invalida' "$tmp/erro"
echo 'PASS: entrada invalida'
for par in 'erro_conversao:conversao para Int fora do intervalo' 'erro_expoente:expoente Int negativo'; do
    nome=${par%%:*}; msg=${par#*:}
    "${AKDLANG_COMPILER:-./akdlangc}" "tests/$nome.akdl" -o "$tmp/$nome"
    if "$tmp/$nome" > /dev/null 2> "$tmp/erro"; then exit 1; else test "$?" -eq 2; fi
    grep -Fq "$msg" "$tmp/erro"
    echo "PASS: $nome"
done
"${AKDLANG_COMPILER:-./akdlangc}" examples/geometria.akdl -o "$tmp/geometria"
printf '5.5\n' | "$tmp/geometria" > "$tmp/geo.txt"
awk '/Area:/ {a=$NF} /Volume:/ {v=$NF} END {if (!(a>95.033177770 && a<95.033177773 && v>696.909970320 && v<696.909970323)) exit 1}' "$tmp/geo.txt"
echo 'PASS: geometria'
echo '13 grupos de regressao passaram.'
for nome in arrays strings string_alias; do
    fonte="tests/$nome.akdl"
    if [ ! -f "$fonte" ]; then fonte="examples/$nome.akdl"; fi
    "${AKDLANG_COMPILER:-./akdlangc}" "$fonte" -o "$tmp/$nome"
    "$tmp/$nome" > "$tmp/$nome.txt"
    diff -u "tests/$nome.txt" "$tmp/$nome.txt"
    echo "PASS: $nome"
done
"${AKDLANG_COMPILER:-./akdlangc}" tests/array_ops.akdl -o "$tmp/array_ops"
printf '7\n' | "$tmp/array_ops" > "$tmp/array_ops.txt"
diff -u tests/array_ops.txt "$tmp/array_ops.txt"
echo 'PASS: array_ops'
"${AKDLANG_COMPILER:-./akdlangc}" tests/file_ops.akdl -o "$tmp/file_ops"
(cd "$tmp"; ./file_ops > file_ops.txt; test ! -e akade-test.txt)
diff -u tests/file_ops.txt "$tmp/file_ops.txt"
echo 'PASS: file_ops'
"${AKDLANG_COMPILER:-./akdlangc}" examples/leitura.akdl -o "$tmp/leitura"
"$tmp/leitura" > "$tmp/leitura.txt"
diff -u dados.txt "$tmp/leitura.txt"
echo 'PASS: leitura'
for par in 'array_index_type:indice deve ser Int' 'array_count:tamanho de array' 'array_initializer:inicializadores excedem' 'array_bare:esperado' 'array_as_scalar:variavel nao e array' 'str_type:tipos incompativeis' 'str_operator:operador incompativel' 'file_wrong_ref:READLINE requer variavel Str'; do
    nome=${par%%:*}; msg=${par#*:}
    if "${AKDLANG_COMPILER:-./akdlangc}" "tests/$nome.akdl" -o "$tmp/$nome" 2> "$tmp/erro"; then echo "FAIL: $nome"; exit 1; fi
    grep -Fq "$msg" "$tmp/erro"
    test ! -e "$tmp/$nome"
    echo "PASS: rejeicao $nome"
done
for par in 'array_neg:indice de array fora dos limites' 'array_high:indice de array fora dos limites' 'array_input_bounds:indice de array fora dos limites' 'int_overflow:overflow Int' 'int_mul_overflow:overflow Int' 'int_pow_overflow:overflow Int' 'int_neg_overflow:overflow Int' 'int_div_zero:divisao Int por zero' 'int_div_overflow:overflow Int' 'int_abs_overflow:overflow Int' 'file_closed:File nulo ou fechado' 'file_null:File nulo ou fechado'; do
    nome=${par%%:*}; msg=${par#*:}
    "${AKDLANG_COMPILER:-./akdlangc}" "tests/$nome.akdl" -o "$tmp/$nome"
    if (cd "$tmp"; "./$nome" < /dev/null > /dev/null 2> erro); then exit 1; else test "$?" -eq 2; fi
    grep -Fq "$msg" "$tmp/erro"
    echo "PASS: $nome"
done
"${AKDLANG_COMPILER:-./akdlangc}" tests/math_nonfinite.akdl -o "$tmp/math_nonfinite"
test "$("$tmp/math_nonfinite")" = '1 0 1'
echo 'PASS: math_nonfinite'
"${AKDLANG_COMPILER:-./akdlangc}" examples/integral.akdl -o "$tmp/integral"
printf '0\n1\n100\n' | "$tmp/integral" > "$tmp/integral.txt"
awk '/Integral \(2N\):/ {v=$NF; ok=(v>0.74682413281 && v<0.74682413283)} END {exit !ok}' "$tmp/integral.txt"
echo 'PASS: integral'
echo '41/41 testes passaram.'
