#!/bin/sh
set -eu
cd "$(dirname "$0")"
export AKDLANG_LANG=C # the tests check the reference texts
command -v node >/dev/null || { echo 'Node.js necessario apenas para os testes das ferramentas do editor.' >&2; exit 2; }
node qa/test-diagnostics.js ./akdlangc "$@"
node qa/test-tools.js ./akdlangc
node qa/test-snippets.js ./akdlangc
python3 localization/editor.py --check
