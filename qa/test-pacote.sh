#!/bin/sh
# The package in a clean Ubuntu 24.04, with Docker:
#   qa/test-pacote.sh dist/akdlang_1.0.0~alpha.2_amd64.deb
# AKDLANG_DOCKER has more options for "docker run", such as those of a proxy.
set -eu
deb=$(realpath "$1")
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
mkdir "$tmp/novo"
# The same package as a later version, to test the update.
dpkg-deb -R "$deb" "$tmp/novo"
version=$(dpkg-deb -f "$deb" Version)
next="${version}+qa1"
dpkg --compare-versions "$next" gt "$version"
sed -i "s/^Version: .*/Version: $next/" "$tmp/novo/DEBIAN/control"
dpkg-deb --root-owner-group -b "$tmp/novo" "$tmp/akdlang-novo.deb" > /dev/null
cp "$deb" "$tmp/akdlang.deb"
cp pacote-no-ubuntu.sh test-installer-80x24.py "$tmp"
chmod 755 "$tmp"
image=ubuntu:24.04
run() { docker run --rm ${AKDLANG_DOCKER:-} -v "$tmp:/pacote:ro" "$image" sh /pacote/pacote-no-ubuntu.sh "$1" > "$tmp/$1.log" 2>&1; }
status=0
pids=
for part in padrao interativa idioma dialog80 dialog120; do run $part & pids="$pids $!"; done
for pid in $pids; do wait "$pid" || status=1; done
for part in padrao interativa idioma dialog80 dialog120; do grep -a '^PASS\|^FAIL' "$tmp/$part.log" || { tail -30 "$tmp/$part.log"; status=1; }; done
cat "$tmp/dialog80.log" "$tmp/dialog120.log"
if [ -n "${AKDLANG_PACKAGE_EVIDENCE:-}" ]; then
    mkdir -p "$AKDLANG_PACKAGE_EVIDENCE"
    cp "$tmp"/*.log "$AKDLANG_PACKAGE_EVIDENCE/"
fi
[ $status = 0 ] || tail -n 30 "$tmp"/*.log
exit $status
