#!/bin/sh
set -eu
cd "$(dirname "$0")"
export AKDLANG_LANG=C # the tests check the reference texts
mkdir -p qa-results
if ! command -v python3 >/dev/null; then echo 'Python 3 necessario apenas para a suite ampliada.' >&2; exit 2; fi
status=0
./testar-regressao.sh > qa-results/regressao.log 2>&1 || status=1
cat qa-results/regressao.log
python3 qa/suite.py "$@" || status=1
python3 qa/test-akqualy.py ./akdlangc || status=1
AKDLANG_GC_STRESS=1 python3 qa/test-akqualy.py ./akdlangc || status=1
exit "$status"
