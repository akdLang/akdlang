#!/usr/bin/env bash
# Run from the repository root. Both revisions come from Git, never the working tree.
set -euo pipefail
export LC_ALL=C PYTHONUTF8=1
base=$(git rev-parse --verify "$1^{commit}")
tested=$(git rev-parse HEAD)
out=$(realpath -m "$2")
mkdir "$out"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
{
  printf 'base=%s\nhead=%s\ntested=%s\nrun=%s\nattempt=%s\n' "$base" "${HEAD_SHA:-$tested}" "$tested" "${GITHUB_RUN_ID:-local}" "${GITHUB_RUN_ATTEMPT:-1}"
  python3 --version
  node --version
  gcc --version
  gcov --version
} > "$out/revisao.txt"
test "$tested" = "${GITHUB_SHA:-$tested}"
for which in base pr; do
  revision=$base
  if [[ $which == pr ]]; then revision=$tested; fi
  mkdir "$tmp/$which"
  git archive "$revision" -- . ':(exclude)qa-results' | tar -x -C "$tmp/$which"
done
git diff --name-only "$base" "$tested" > "$out/alteracoes.txt"
cd "$tmp/pr"
status=0
run() {
  local log=$1
  shift
  echo "Executando $log"
  if ! "$@" > "$out/$log.log" 2>&1; then
    # The totals at the end do not say which cases failed, or why.
    grep -aE '^(FAIL|servidor)' "$out/$log.log" | cut -c1-2000 | head -n 60 || true
    tail -n 25 "$out/$log.log"
    status=1
  else
    # A server that needed another attempt is not a failure, but must be seen.
    grep -aE '^servidor' "$out/$log.log" | cut -c1-2000 || true
  fi
}
# Never fall back to the checked-in compiler if the build fails.
./build.sh > "$out/build.log" 2>&1 || { cat "$out/build.log"; exit 1; }
sha256sum akdlangc > "$out/binario.sha256"
run cli-oficial sh qa/test-cli-oficial.sh
run declaracoes python3 qa/test-declarations.py ./akdlangc
run declaracoes-stress env AKDLANG_GC_STRESS=1 python3 qa/test-declarations.py ./akdlangc
run declaracoes-editor node qa/test-declarations-editor.js
run namespaces python3 qa/test-namespaces.py ./akdlangc --report "$out/namespaces"
run namespaces-stress env AKDLANG_GC_STRESS=1 python3 qa/test-namespaces.py ./akdlangc --report "$out/namespaces-stress"
run namespaces-editor node qa/test-namespaces-editor.js
run aninhamento python3 qa/test-nesting.py ./akdlangc
run servidores python3 qa/test-servidores.py
run regressao ./testar-regressao.sh
run akqualy python3 qa/test-akqualy.py ./akdlangc
run akqualy-stress env AKDLANG_GC_STRESS=1 python3 qa/test-akqualy.py ./akdlangc
run ampliada python3 .github/qa/capturar.py qa/suite.py "$out" --seed 20261215 --report "$out/ampliada"
run memoria python3 .github/qa/capturar.py qa/test-memory.py "$out"
run poo-lifetime python3 qa/bound_lifetime.py
run poo-benchmark python3 qa/poo_benchmark.py
run editor ./testar-ferramentas.sh
run editor-startup node qa/test-editor-startup.js ./akdlangc
run editor-diagnostics node qa/test-editor-diagnostics.js ./akdlangc
run sanitizers ./testar-memoria-sanitizada.sh
run estresse env AKDLANG_GC_STRESS=1 python3 qa/suite.py --seed 20261215 --report "$out/estresse"
# Deliveries of the Sprint 10. Each one ends with an error if a check fails.
run idiomas sh -c 'python3 locales/gerar.py --check && python3 qa/test-idiomas.py ./akdlangc'
run aplicacoes python3 applications/testar.py ./akdlangc
run documentacao python3 qa/test-docs.py ./akdlangc
for which in base pr; do
  cd "$tmp/$which"
  revision=$base
  if [[ $which == pr ]]; then revision=$tested; fi
  run "cobertura-$which" env AKD_COVERAGE_REVISION="$revision" ./medir-cobertura.sh
  reports=qa-results/coverage
  if [[ ! -d "$reports" && "$which" == base ]]; then reports=qa-results/cobertura; fi
  if [[ -d "$reports" ]]; then
    cp -R "$reports" "$out/coverage-$which"
  fi
done
cd "$tmp/pr"
# Rebuild the reference compiler, even if its binary is tracked in Git.
benchmark() {
  (cd "$tmp/base" && ./build.sh) > "$out/build-base.log" 2>&1 || return 1
  python3 qa/benchmark-compiler.py "$tmp/base/akdlangc" ./akdlangc > "$out/benchmark.json" || return 1
  python3 - "$out/benchmark.json" <<'PYBENCH'
import json, sys
rows = json.load(open(sys.argv[1]))["results"]
if len(rows) != 12:
    raise SystemExit("Incomplete benchmark")
for row in rows:
    print("{mode} {size} {change_pct:+.2f}%".format(**row))
PYBENCH
}
run benchmark benchmark
if grep -q '"alert": true' "$out/benchmark.json" 2>/dev/null; then
  echo "::warning::Possible compiler slowdown. Review benchmark.json in the QA artifact."
fi
run validacao python3 .github/qa/validar.py "$out" "$tmp/base"
cat "$out/validacao.log"
exit "$status"

