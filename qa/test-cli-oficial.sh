#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
version=$(./akdlangc --version)
test "$version" = "$(printf '%s\n' "akdLang SE 1.0.0-alpha.2" "Standard Edition" "Academic Knowledge Development Language" "Target: x86_64-linux")"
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
for cli in ./akdlangc ./akdlang; do
    if "$cli" --lang pt-BR exec "$tmp/case.akd" > "$tmp/out" 2> "$tmp/err"; then exit 1; else test "$?" -eq 2; fi
    test ! -s "$tmp/out"
    grep -Fx "akdLang: erro: o arquivo fonte deve usar a extensão .akdl: $tmp/case.akd" "$tmp/err"
done
echo 'PASS CLI OFICIAL: alias, version, exec, legacy rejection'
