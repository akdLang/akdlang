#!/bin/sh
# Test the same Ubuntu-built compiler in an isolated target distribution.
# Core and dynamic-library checks are deliberately reported separately.
set -eu
root=$1
tier=$2
compiler="$root/akdlangc"
export HOME=/tmp/akd-home
mkdir -p "$HOME"
cd /tmp
printf 'Distribution: '; cat /etc/os-release
uname -m
test "$(uname -m)" = x86_64
version=$(sed -n 's/^#define AKDLANG_VERSION "\(.*\)"/\1/p' "$root/versao.h")
test "$("$compiler" --version | head -n 1)" = "akdLang SE $version"
check() {
    label=$1
    src=$2
    expected=$3
    out=$("$compiler" --lang en-US exec "$src")
    if [ "$out" != "$expected" ]; then
        printf 'FAIL %s\nExpected:\n%s\nActual:\n%s\n' "$label" "$expected" "$out" >&2
        exit 1
    fi
    printf 'PASS %s\n' "$label"
}
case "$tier" in
    core)
        check namespaces "$root/examples/namespaces/main.akdl" "$(printf '15\n50\n65')"
        check lists-oop "$root/examples/collections/listas.akdl" "$(printf 'Ana Caio! 1\nBia 2')"
        cat > /tmp/exact.akdl <<'AKDL'
CALL_LIB AKMAG;
Int Fcc_MAIN() ::
    Psh >> Fcc_BIGFACT(30) \L;
    ret 0;
::EFcc
AKDL
        check bigint /tmp/exact.akdl 265252859812191058636308480000000
        AKDLANG_GC_STRESS=1 check lists-oop-stress "$root/examples/collections/listas.akdl" "$(printf 'Ana Caio! 1\nBia 2')"
        "$compiler" /tmp/exact.akdl -o /tmp/akd-exact
        test "$(/tmp/akd-exact)" = 265252859812191058636308480000000
        printf 'PASS standalone executable\n'
        ;;
    native)
        # SQLite and PCRE exercise library loading; they do not require servers.
        cat > /tmp/sqlite.akdl <<'AKDL'
CALL_LIB AKDB;
CALL_LIB AKJSON;
Int Fcc_MAIN() ::
    Database $VR_DB = Fcc_DBOPEN("sqlite", ":memory:", 5000);
    IF $VR_DB == NULL ::
        Psh >> Fcc_DBERR() \L;
        ret 1;
    ::EIF
    Json $VR_NADA;
    DbResult $VR_R = Fcc_DBQUERY($VR_DB, "select 42", $VR_NADA);
    Psh >> Fcc_DBINT($VR_R, 0, 0) \L;
    Fcc_DBCLOSE($VR_DB);
    ret 0;
::EFcc
AKDL
        check sqlite /tmp/sqlite.akdl 42
        check regex "$root/examples/libraries/akregex.akdl" "$(printf '2026-01-05, 2026-02-10\nde 05/01/2026 a 10/02/2026')"
        ;;
    *) exit 2 ;;
esac
