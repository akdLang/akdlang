#!/bin/sh
set -eu
cd "$(dirname "$0")"
command -v node >/dev/null || { echo 'Node.js necessario apenas para os testes das ferramentas do editor.' >&2; exit 2; }
node qa/test-diagnostics.js ./akadec "$@"
node qa/test-tools.js ./akadec
node qa/test-snippets.js ./akadec
