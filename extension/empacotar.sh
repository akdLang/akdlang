#!/bin/sh
# Builds dist/akdlang-VERSION.vsix. VSCE says where the tool of Microsoft is.
set -eu
cd "$(dirname "$0")/.."
python3 locales/editor.py --check
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
python3 extension/gerar.py "$T/e"
mkdir -p dist
V=$(node -p "require('$T/e/package.json').version")
out=$PWD/dist/akdlang-$V.vsix
(cd "$T/e" && ${VSCE:-npx --yes @vscode/vsce@4.1.1} package --allow-missing-repository -o "$out" >/dev/null)
echo "dist/akdlang-$V.vsix"
