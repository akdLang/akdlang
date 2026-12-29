#!/usr/bin/env bash
set -euo pipefail
id=$1 base=$2 out=$3
docker exec -u ubuntu "$id" mongod --version
status=0
docker exec -u ubuntu "$id" bash .github/qa/executar.sh "$base" /tmp/evidence || status=$?
mkdir -p "$out"
docker exec -u ubuntu "$id" tar -C /tmp/evidence -cf - . | tar -C "$out" -xf -
(cd "$out"; find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 -r sha256sum > SHA256SUMS)
exit "$status"
