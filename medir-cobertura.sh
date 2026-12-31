#!/bin/sh
# Instrument compiler and embedded runtime; uses separate test binaries.
set -eu
cd "$(dirname "$0")"
export AKDLANG_LANG=C # the tests check the reference texts
root=$(pwd)
for tool in cc c++ nm gcov python3; do command -v "$tool" >/dev/null || { echo "Ferramenta ausente: $tool" >&2; exit 2; }; done
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
mkdir -p qa-results/coverage
cc -std=c11 -O0 -g --coverage -fno-pie -c "$root/runtime.c" -o "$tmp/runtime.o"
cc --coverage -static -fno-pie -no-pie "$tmp/runtime.o" -lgmp -lm -o "$tmp/runtime"
cc -std=c11 -O0 -g --coverage -fno-pie -c "$root/runtime_native.c" -o "$tmp/runtime_native.o"
cc --coverage -fno-pie -no-pie "$tmp/runtime_native.o" -l:libgmp.a -lm -ldl -o "$tmp/runtime-native"
python3 "$root/embutir-runtime.py" "$tmp/runtime" "$tmp/runtime-native" > "$tmp/runtime_blob.h"
c++ -std=c++17 -O0 -g --coverage -I"$tmp" -c "$root/akdlangc.cpp" -o "$tmp/akdlangc.o"
c++ --coverage "$tmp/akdlangc.o" -o "$tmp/akdlangc-cov"
# Both measurements use identical compiler instrumentation and cumulative counters.
AKDLANG_COMPILER="$tmp/akdlangc-cov" ./testar-regressao.sh > qa-results/coverage/regressao.log 2>&1
(cd "$tmp"; gcov -b -c -o "$tmp/akdlangc.o" "$root/akdlangc.cpp" > baseline.log; cat *.cpp.gcov *.hpp.gcov > "$root/qa-results/coverage/antes.gcov"; cp baseline.log "$root/qa-results/coverage/antes.log")
status=0
python3 qa/suite.py --compiler "$tmp/akdlangc-cov" --report qa-results/coverage/execution > qa-results/coverage/ampliado.log || status=1
python3 qa/test-memory.py --compiler "$tmp/akdlangc-cov" > qa-results/coverage/memoria.log || status=1
python3 qa/test-declarations.py "$tmp/akdlangc-cov" > qa-results/coverage/declaracoes.log || status=1
python3 qa/test-akqualy.py "$tmp/akdlangc-cov" > qa-results/coverage/akqualy.log || status=1
python3 qa/test-namespaces.py "$tmp/akdlangc-cov" > qa-results/coverage/namespaces.log || status=1
# Exercise the native debugger through normal process exit so gcov flushes
# the runtime counters. The editor adapter can terminate a stopped process.
cat > "$tmp/debug.akdl" <<'EOF'
Int Fcc_MAIN() ::
 Bool $VR_B;
 Int $VR_I = 0;
 $VR_B = TRUE;
 Psh >> $VR_B;
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/debug.akdl" -o "$tmp/debug" > qa-results/coverage/debug.log
printf 'go\ngo\ngo\ngo\ngo\n' | "$tmp/debug" 3<&0 4>qa-results/coverage/debug.events > "$tmp/stdout"
test "$(cat "$tmp/stdout")" = 1
grep -Fxq "$(printf 'VAR\t$VR_B\t11\t0')" qa-results/coverage/debug.events
grep -Fxq "$(printf 'VAR\t$VR_B\t11\t1')" qa-results/coverage/debug.events
# A separate run keeps the historical Bool probe unchanged. Check the
# zero-initialized slot, then its unsigned upper bound after a function call.
cat > "$tmp/byte-debug.akdl" <<'EOF'
Byte Fcc_ECO(Byte $VR_N) :: ret $VR_N; ::EFcc
Int Fcc_MAIN() ::
 Byte $VR_B;
 $VR_B = Fcc_ECO(Byte(255));
 Psh >> $VR_B;
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/byte-debug.akdl" -o "$tmp/byte-debug" > qa-results/coverage/byte-debug.log
printf 'go\ngo\ngo\ngo\ngo\n' | "$tmp/byte-debug" 3<&0 4>qa-results/coverage/byte-debug.events > "$tmp/byte-stdout"
test "$(cat "$tmp/byte-stdout")" = 255
grep -Fxq "$(printf 'VAR\t$VR_B\t12\t0')" qa-results/coverage/byte-debug.events
grep -Fxq "$(printf 'VAR\t$VR_N\t12\t255')" qa-results/coverage/byte-debug.events
grep -Fxq "$(printf 'VAR\t$VR_B\t12\t255')" qa-results/coverage/byte-debug.events
# UTF-8 stdin and scalar previews over separate descriptors.
cat > "$tmp/char-debug.akdl" <<'EOF'
Int Fcc_MAIN() ::
 Char $VR_C;
 Scn << $VR_C;
 Str $VR_S=Str($VR_C);
 Vector $VT_V[2]={Int($VR_C),0};
 Psh >> $VR_C;
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/char-debug.akdl" -o "$tmp/char-debug" > qa-results/coverage/char-debug.log
printf 'go\ngo\ngo\ngo\ngo\ngo\n' > "$tmp/commands"
printf '😀' | "$tmp/char-debug" 3<"$tmp/commands" 4>qa-results/coverage/char-debug.events > "$tmp/char-output"
printf '😀' | cmp - "$tmp/char-output"
grep -Fxq "$(printf 'VAR\t$VR_C\t13\tU+0000')" qa-results/coverage/char-debug.events
grep -Fxq "$(printf 'VAR\t$VR_C\t13\tU+1F600')" qa-results/coverage/char-debug.events
grep -Fxq "$(printf 'VAR\t$VR_S\t3\t"\\xf0\\x9f\\x98\\x80"')" qa-results/coverage/char-debug.events
grep -Fxq "$(printf 'VAR\t$VT_V\t7\t[2 x 1] {128512, 0}')" qa-results/coverage/char-debug.events
# ENUM shows its ordinal. CONST keeps its value visible to the debugger.
cat > "$tmp/enum-debug.akdl" <<'EOF'
ENUM Cor :: VERMELHO, VERDE, AZUL ::EENUM
Int Fcc_MAIN() ::
 CONST Int $VR_K = -5;
 Cor $VR_C;
 $VR_C = AZUL;
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/enum-debug.akdl" -o "$tmp/enum-debug" > qa-results/coverage/enum-debug.log
printf 'go\ngo\ngo\ngo\n' | "$tmp/enum-debug" 3<&0 4>qa-results/coverage/enum-debug.events
grep -Fxq "$(printf 'VAR\t$VR_K\t0\t-5')" qa-results/coverage/enum-debug.events
grep -Fxq "$(printf 'VAR\t$VR_C\t15\t0')" qa-results/coverage/enum-debug.events
grep -Fxq "$(printf 'VAR\t$VR_C\t15\t2')" qa-results/coverage/enum-debug.events
# STRUCT appears as its fields. A path above 255 bytes is left out, and the
# variables after it are still shown.
long=$(printf 'A%.0s' $(seq 1 250))
cat > "$tmp/struct-debug.akdl" <<EOF
STRUCT Aluno :: Str \$VR_NOME; Int \$VR_IDADE; Int \$VR_$long; ::ESTRUCT
Int Fcc_MAIN() ::
 Aluno \$VR_A;
 \$VR_A.\$VR_NOME = "Ana"; \$VR_A.\$VR_IDADE = 20;
 Int \$VR_Z = 7;
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/struct-debug.akdl" -o "$tmp/struct-debug" > qa-results/coverage/struct-debug.log
printf 'go\ngo\ngo\ngo\ngo\n' | "$tmp/struct-debug" 3<&0 4>qa-results/coverage/struct-debug.events
grep -Fxq "$(printf 'VAR\t$VR_A.$VR_NOME\t3\t"Ana"')" qa-results/coverage/struct-debug.events
grep -Fxq "$(printf 'VAR\t$VR_A.$VR_IDADE\t0\t20')" qa-results/coverage/struct-debug.events
grep -Fxq "$(printf 'VAR\t$VR_Z\t0\t7')" qa-results/coverage/struct-debug.events
if grep -Fq "$long" qa-results/coverage/struct-debug.events; then exit 1; fi
# A LIVE STRUCT variable appears as a reference, without its fields.
cat > "$tmp/live-debug.akdl" <<EOF
LIVE STRUCT No :: Int \$VR_V; No \$VR_P; ::ESTRUCT
Int Fcc_MAIN() ::
 No \$VR_A;
 No \$VR_B = NULL;
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/live-debug.akdl" -o "$tmp/live-debug" > qa-results/coverage/live-debug.log
printf 'go\ngo\ngo\ngo\n' | "$tmp/live-debug" 3<&0 4>qa-results/coverage/live-debug.events
grep -Fxq "$(printf 'VAR\t$VR_A\t16\t<referencia>')" qa-results/coverage/live-debug.events
grep -Fxq "$(printf 'VAR\t$VR_B\t16\t<nulo>')" qa-results/coverage/live-debug.events
# An array in the heap shows its shape. One that was not created is null.
cat > "$tmp/array-debug.akdl" <<'EOF'
CLASS P :: PUBLIC Int $VR_N; ::ECLASS
Int Fcc_MAIN() ::
 Int $VR_N = 2;
 IF 0 :: Int $VR_X[$VR_N]; ::EIF
 Int $VR_A[$VR_N] = {3, 4};
 Double $VR_M[3][4] = {{0.5}};
 P $VR_P[$VR_N]; $VR_P[0] = NEW P();
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/array-debug.akdl" -o "$tmp/array-debug" > qa-results/coverage/array-debug.log
yes go | head -50 | "$tmp/array-debug" 3<&0 4>qa-results/coverage/array-debug.events
grep -Fxq "$(printf 'VAR\t$VR_X\t0\t<nulo>')" qa-results/coverage/array-debug.events
grep -Fxq "$(printf 'VAR\t$VR_A\t0\t[2] {3, 4}')" qa-results/coverage/array-debug.events
grep -Fxq "$(printf 'VAR\t$VR_M\t2\t[3 x 4] {0.5, 0, 0, 0, 0, 0, 0, 0, ...}')" qa-results/coverage/array-debug.events
grep -Fxq "$(printf 'VAR\t$VR_P\t19\t[2] {<referencia>, <nulo>}')" qa-results/coverage/array-debug.events
# A List shows its first items, also while Fcc_SORT uses it.
cat > "$tmp/list-debug.akdl" <<'EOF'
CLASS P :: PUBLIC Int $VR_N; PUBLIC STATIC List<Int> $VR_G; ::ECLASS
Int Fcc_C(Int $VR_A, Int $VR_B) ::
 List<Int> $VR_T = P.$VR_G;
 ret $VR_A - $VR_B;
::EFcc
Int Fcc_MAIN() ::
 IF 0 :: List<Int> $VR_X; ::EIF
 List<Int> $VR_I; $VR_I.Fcc_ADD(4); $VR_I.Fcc_ADD(3);
 List<Str> $VR_S; $VR_S.Fcc_ADD("a\"b\n"); $VR_S.Fcc_ADD("0123456789012345678901234567890123456789012345678901234567890123456789012345678901");
 List<Double> $VR_D; WHILE $VR_D.Fcc_LEN() < 9 :: $VR_D.Fcc_ADD(0.5); ::EWHILE
 List<Float> $VR_F; $VR_F.Fcc_ADD(0.5);
 List<Char> $VR_H; $VR_H.Fcc_ADD('z');
 List<P> $VR_P; $VR_P.Fcc_ADD(NEW P()); $VR_P.Fcc_ADD(NULL);
 P.$VR_G = $VR_I; $VR_I.Fcc_SORT(Fcc_C);
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/list-debug.akdl" -o "$tmp/list-debug" > qa-results/coverage/list-debug.log
yes go | head -200 | "$tmp/list-debug" 3<&0 4>qa-results/coverage/list-debug.events
for shown in 'X\t20\t<nulo>' 'I\t20\t[2] {4, 3}' 'T\t20\t[2] {4, 3}' 'I\t20\t[2] {3, 4}' 'F\t20\t[1] {0.5}' 'H\t20\t[1] {U+007A}' \
 'P\t20\t[2] {<referencia>, <nulo>}' 'D\t20\t[9] {0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, ...}'; do
 grep -Fxq "$(printf 'VAR\t$VR_%b' "$shown")" qa-results/coverage/list-debug.events
done
grep -Fxq 'VAR	$VR_S	20	[2] {"a\"b\x0a", "01234567890123456789012345678901234567890123456789012345678901234567890123456789..."}' qa-results/coverage/list-debug.events
# A Map shows its first keys and values, in the order of insertion.
cat > "$tmp/map-debug.akdl" <<'EOF'
Int Fcc_MAIN() ::
 IF 0 :: Map<Str, Int> $VR_X; ::EIF
 Map<Str, Int> $VR_S; $VR_S["b"] = 3; $VR_S["a"] = 4; $VR_S.Fcc_REMOVE("b");
 Map<Int, Double> $VR_D; WHILE $VR_D.Fcc_LEN() < 9 :: $VR_D[$VR_D.Fcc_LEN()] = 0.5; ::EWHILE
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/map-debug.akdl" -o "$tmp/map-debug" > qa-results/coverage/map-debug.log
yes go | head -50 | "$tmp/map-debug" 3<&0 4>qa-results/coverage/map-debug.events
for shown in 'X\t21\t<nulo>' 'S\t21\t[1] {"a": 4}' 'D\t21\t[9] {0: 0.5, 1: 0.5, 2: 0.5, 3: 0.5, 4: 0.5, 5: 0.5, 6: 0.5, 7: 0.5, ...}'; do
 grep -Fxq "$(printf 'VAR\t$VR_%b' "$shown")" qa-results/coverage/map-debug.events
done
# The debugger stops at CATCH, with the error.
cat > "$tmp/try-debug.akdl" <<'EOF'
Int Fcc_X() :: ret Int("x"); ::EFcc
Int Fcc_MAIN() ::
 TRY ::
  Fcc_X();
 ::ETRY
 CATCH Error $VR_E ::
  Psh >> 1;
 ::ECATCH
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/try-debug.akdl" -o "$tmp/try-debug" > qa-results/coverage/try-debug.log
yes go | head -50 | "$tmp/try-debug" 3<&0 4>qa-results/coverage/try-debug.events
for shown in 'MESSAGE\t3\t"texto Int invalido"' 'LINE\t0\t1' 'CODE\t3\t"R039"'; do
 grep -Fxq "$(printf 'VAR\t$VR_E.$VR_%b' "$shown")" qa-results/coverage/try-debug.events
done
# A REF parameter shows the value of the argument, and a STRUCT its fields.
cat > "$tmp/ref-debug.akdl" <<'EOF'
STRUCT P :: Int $VR_X; Int $VR_Y; ::ESTRUCT
Void Fcc_F(REF Int $VR_R, REF P $VR_S) ::
 $VR_R = 6; $VR_S.$VR_Y = 7;
 ret;
::EFcc
Int Fcc_MAIN() ::
 Int $VR_A = 5; P $VR_P;
 Fcc_F(REF $VR_A, REF $VR_P);
 ret 0;
::EFcc
EOF
"$tmp/akdlangc-cov" --debug "$tmp/ref-debug.akdl" -o "$tmp/ref-debug" > qa-results/coverage/ref-debug.log
printf 'go\ngo\ngo\ngo\ngo\ngo\ngo\n' | "$tmp/ref-debug" 3<&0 4>qa-results/coverage/ref-debug.events
grep -Fxq "$(printf 'VAR\t$VR_R\t0\t5')" qa-results/coverage/ref-debug.events
grep -Fxq "$(printf 'VAR\t$VR_R\t0\t6')" qa-results/coverage/ref-debug.events
grep -Fxq "$(printf 'VAR\t$VR_S.$VR_Y\t0\t7')" qa-results/coverage/ref-debug.events
# Void returns to the same caller frame after both ret; and fallthrough.
"$tmp/akdlangc-cov" --debug examples/void-echo.akdl -o "$tmp/void-debug" > qa-results/coverage/void-debug.log
printf 'go\ngo\ngo\ngo\ngo\ngo\ngo\ngo\ngo\n' | "$tmp/void-debug" 3<&0 4>qa-results/coverage/void-debug.events > "$tmp/void-output"
printf 'AB!' | cmp - "$tmp/void-output"
awk '$1=="STOP" && $4=="Fcc_MAIN" {if (++n==1) frame=$3; if (frame!=$3) exit 1}
     $1=="STOP" && $4=="Fcc_ECHO" && $2==2 {calls++}
     END {if (n!=3 || calls!=2) exit 1}' qa-results/coverage/void-debug.events
# Recovery must report all four independent errors in one editor request.
cat > "$tmp/void-invalid.akdl" <<'EOF'
Void Fcc_P() ::
 ret 0;
::EFcc
Int Fcc_MAIN() ::
 Psh >> Fcc_P();
 (Fcc_P());
 ret;
::EFcc
EOF
rc=0
"$tmp/akdlangc-cov" --check-all "$tmp/void-invalid.akdl" >qa-results/coverage/void-invalid.log 2>&1 || rc=$?
test "$rc" = 1
python3 - <<'CHECK'
import json
from pathlib import Path
lines=Path('qa-results/coverage/void-invalid.log').read_text().splitlines()
items=[json.loads(line[9:]) for line in lines if line.startswith("AKD_DIAG ")]
expected=[(2,"ret em Void exige apenas ';'"), (5,"chamada Void sem valor: use como instrucao"),
          (6,"instrucao nao suportada"), (7,"ret sem valor requer funcao Void")]
if [(d["line"],d["message"]) for d in items]!=expected:
    raise SystemExit("Diagnósticos Void divergentes: "+repr(items))
CHECK
# A missing semicolon must not hide the statement on the following line.
cat > "$tmp/control-invalid.akdl" <<'EOF'
Int Fcc_MAIN() ::
 Psh >> 1
 BREAK;
 Psh >> 2
 SWITCH 1 ::
  CASE 1 :: Psh >> $VR_Q; ::ECASE
 ::ESWITCH
 CONTINUE;
 ret 0;
::EFcc
EOF
rc=0
"$tmp/akdlangc-cov" --check-all "$tmp/control-invalid.akdl" >qa-results/coverage/control-invalid.log 2>&1 || rc=$?
test "$rc" = 1
python3 - <<'CHECK'
import json
from pathlib import Path
lines=Path('qa-results/coverage/control-invalid.log').read_text().splitlines()
items=[json.loads(line[9:]) for line in lines if line.startswith("AKD_DIAG ")]
expected=[(2,"esperado ';'"), (3,"BREAK fora de laco"), (4,"esperado ';'"),
          (6,"variavel nao declarada: $VR_Q"), (8,"CONTINUE fora de laco")]
if [(d["line"],d["message"]) for d in items]!=expected:
    raise SystemExit("Diagnósticos de controle divergentes: "+repr(items))
CHECK
# Lexical recovery resumes after each error, but an open comment hides the rest.
cat > "$tmp/lex-invalid.akdl" <<'EOF'
Int Fcc_MAIN() ::
 Psh >> "aberta;
 Psh >> 1 @ 2;
 /* aberto
 Psh >> 3 @ "4;
EOF
rc=0
"$tmp/akdlangc-cov" --check-all "$tmp/lex-invalid.akdl" >qa-results/coverage/lex-invalid.log 2>&1 || rc=$?
test "$rc" = 1
python3 - <<'CHECK'
import json
from pathlib import Path
lines=Path('qa-results/coverage/lex-invalid.log').read_text().splitlines()
items=[json.loads(line[9:]) for line in lines if line.startswith("AKD_DIAG ")]
expected=[(2,"string sem fechamento"), (3,"caractere nao reconhecido: @"), (4,"comentario sem fechamento")]
if [(d["line"],d["message"]) for d in items]!=expected:
    raise SystemExit("Diagnósticos léxicos divergentes: "+repr(items))
CHECK
# Stops inside imported files, and an error in one of them seen from the editor.
mkdir -p "$tmp/modules"
printf 'Int Fcc_BASE() ::\n ret 2;\n::EFcc\n' > "$tmp/modules/base.akdl"
printf 'IMPORT "base.akdl";\nInt Fcc_DOBRO(Int $VR_N) ::\n ret Fcc_BASE()*$VR_N;\n::EFcc\n' > "$tmp/modules/util.akdl"
printf 'IMPORT "util.akdl";\nInt Fcc_MAIN() ::\n Psh >> Fcc_DOBRO(4);\n ret 0;\n::EFcc\n' > "$tmp/modules/main.akdl"
"$tmp/akdlangc-cov" --debug "$tmp/modules/main.akdl" -o "$tmp/modules/main" > qa-results/coverage/module-debug.log
printf 'go\ngo\ngo\ngo\ngo\n' | "$tmp/modules/main" 3<&0 4>qa-results/coverage/module-debug.events > "$tmp/module-stdout"
test "$(cat "$tmp/module-stdout")" = 8
grep -q "Fcc_BASE.*/modules/base\.akdl" qa-results/coverage/module-debug.events
printf 'Int Fcc_BASE() ::\n ret $VR_X;\n::EFcc\n' > "$tmp/modules/base.akdl"
rc=0
"$tmp/akdlangc-cov" --check-editor "$tmp/modules/main.akdl" < "$tmp/modules/main.akdl" >qa-results/coverage/module-invalid.log 2>&1 || rc=$?
test "$rc" = 1
grep -q '"token":"$VR_X".*"import":{"line":1,' qa-results/coverage/module-invalid.log
python3 qa/metadata.py "$tmp/akdlangc-cov" > qa-results/coverage/metadata.log
# Simulated failures: memory, files, network, components and invalid sources.
./qa/test-falhas.sh "$tmp" --coverage > qa-results/coverage/falhas.log 2>&1 || status=1
(cd "$tmp"; gcov -b -c -o "$tmp/akdlangc.o" "$root/akdlangc.cpp" > after.log; cat *.cpp.gcov *.hpp.gcov > "$root/qa-results/coverage/depois.gcov"; cp after.log "$root/qa-results/coverage/depois.log")
./qa/test-fenv.sh "$tmp/runtime.o" --coverage > qa-results/coverage/fenv.log
(cd "$tmp"; gcov -b -c -o "$tmp/runtime.o" "$root/runtime.c" > runtime.log; cp runtime.c.gcov "$root/qa-results/coverage/runtime.gcov"; cp runtime.log "$root/qa-results/coverage/runtime.log")
# The same runtime inside programs that use a compiled library, apart from the totals above.
(cd "$tmp"; gcov -b -c -o "$tmp/runtime_native.o" "$root/runtime_native.c" > runtime_native.log; cp runtime_native.c.gcov "$root/qa-results/coverage/runtime_native.gcov"; cp runtime_native.log "$root/qa-results/coverage/runtime_native.log")
sed -n "/runtime_native.c'/,/^$/p" qa-results/coverage/runtime_native.log
AKD_COVERAGE_STATUS=$status python3 - <<'PY'
from pathlib import Path
import re,json,os,subprocess
p=Path('qa-results/coverage')
revision = os.environ.get("AKD_COVERAGE_REVISION")
if not revision:
    try:
        revision = subprocess.check_output(["git","describe","--always","--dirty","--abbrev=40"],stderr=subprocess.DEVNULL,text=True).strip()
    except (OSError, subprocess.CalledProcessError):
        revision = None
result={"revision":revision, "gcov":subprocess.check_output(["gcov","--version"],text=True).splitlines()[0],
        "status": "partial" if int(os.environ["AKD_COVERAGE_STATUS"]) else "passed"}
for tag in ['antes','depois']:
    result[tag]=subprocess.check_output(['python3','qa/compiler-coverage.py',p/(tag+'.log')],text=True).strip()
    print(tag.upper()+' — compiler\n'+result[tag])
s=(p/'runtime.log').read_text()
block=re.search(r"File '[^']*runtime\.c'\n(.*?)(?:\n\n|\Z)",s,re.S)
if not block: raise SystemExit('Relatorio runtime nao localizado')
print('RUNTIME — runtime.c\n'+block.group(1))
result['runtime']=block.group(1)
(p/'resumo.json').write_text(json.dumps(result,indent=2))
PY
# Every source file, libraries included. The totals above do not change.
python3 qa/cobertura-arquivos.py "$tmp" > qa-results/coverage/arquivos.txt
cat qa-results/coverage/arquivos.txt
exit "$status"
