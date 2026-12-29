#!/usr/bin/env bash
# Use the exact Git revisions consumed by executar.sh. Never build on the host.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
base=$(git rev-parse --verify "${1:?base revision required}^{commit}")
out=$(realpath -m "${2:?new evidence directory required}")
test ! -e "$out" || { echo "Output already exists: $out" >&2; exit 2; }
mongo=$(awk '/MONGO: mongo@sha256:/{print $2}' .github/workflows/qualidade.yml)
test -n "$mongo"
docker build --build-arg MONGO="$mongo" -t akd-qa .github/qa
id=$(docker create -w /src --network none -v "$PWD:/src:ro" akd-qa \
  bash -c 'mongod --version && exec bash .github/qa/executar.sh "$1" /evidence/run' local "$base")
trap 'docker rm -f "$id" >/dev/null' EXIT
status=0
docker start -a "$id" || status=$?
mkdir -p "$out"
docker cp "$id:/evidence/run/." "$out"
(cd "$out"; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 -r sha256sum > SHA256SUMS)
exit "$status"
