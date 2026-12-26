#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
version=$(./akdlangc --version)
test "$version" = "$(./akdlang --version)"
test "$version" = "$(PATH="$PWD:$PATH" akdlang --version)"
cat > "$tmp/case.akdl" <<'EOF'
Int Fcc_MAIN() ::
    Psh >> 42 \L;
    ret 0;
::EFcc
EOF
test "$(./akdlang exec "$tmp/case.akdl")" = 42
cp "$tmp/case.akdl" "$tmp/case.akd"
if ./akdlang exec "$tmp/case.akd" > "$tmp/out" 2> "$tmp/err"; then exit 1; else test "$?" -eq 2; fi
test ! -s "$tmp/out"
echo 'PASS CLI OFICIAL: alias, version, exec, legacy rejection'
