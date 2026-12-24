#!/bin/sh
# Builds the Debian package from the files known to Git: dist/akdlang_*.deb
#   ./empacotar.sh            package
#   ./empacotar.sh --source   source package, without signature, for a PPA
set -eu
cd "$(dirname "$0")"
version=$(sed -n 's/^#define AKDLANG_VERSION "\(.*\)"/\1/p' versao.h)
package=$(dpkg-parsechangelog -S Version)
# 1.0.0-alpha.1 is 1.0.0~alpha.1 there, which comes before 1.0.0.
if [ "$(echo "$version" | sed 's/-/~/')" != "$(echo "$package" | sed 's/[+-].*//')" ]; then
    echo "versao.h tem $version e debian/changelog tem $package" >&2
    exit 1
fi
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
mkdir "$tmp/akdlang-$package"
git ls-files -z | xargs -0 cp --parents -P -t "$tmp/akdlang-$package"
cd "$tmp/akdlang-$package"
if [ "${1:-}" = --source ]; then
    dpkg-buildpackage -S -us -uc -d
else
    rm akdlangc # never packed: it is built here
    dpkg-buildpackage -b -us -uc
fi
cd - > /dev/null
mkdir -p dist
find "$tmp" -maxdepth 1 -type f -exec mv -t dist {} +
cd dist
sha256sum akdlang_* > SHA256SUMS
cat SHA256SUMS
