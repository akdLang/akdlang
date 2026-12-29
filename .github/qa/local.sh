#!/usr/bin/env bash
# Compare committed trees in a disposable Ubuntu environment.
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
base=$(git rev-parse --verify "${1:?base revision required}^{commit}")
out=$(realpath -m "${2:?new evidence directory required}")
test ! -e "$out" || { echo "Output already exists: $out" >&2; exit 2; }
mongo=$(awk '/MONGO: mongo@sha256:/{print $2}' .github/workflows/qualidade.yml)
test -n "$mongo"
tmp=$(mktemp -d)
id=
cleanup() {
  if [[ -n $id ]]; then docker rm -f "$id" >/dev/null; fi
  rm -rf "$tmp"
}
trap cleanup EXIT
opts=(-w /src -v "$PWD:/src:ro" -e LC_ALL=C -e PYTHONUTF8=1 -e AKD_MONGOD=/usr/local/bin/mongod)
if [[ ${AKD_QA_TMPFS:-0} == 1 ]]; then
  # VFS copies each image layer in full. Install into a single writable layer.
  if [[ -n ${AKD_QA_MONGOD_CACHE:-} ]]; then
    cp -- "$AKD_QA_MONGOD_CACHE" "$tmp/mongod"
    # This pair is from the image pinned in qualidade.yml. Reject stale caches.
    test "$mongo" = mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c || {
      echo 'MongoDB pin changed. Unset AKD_QA_MONGOD_CACHE.' >&2
      exit 2
    }
    echo "26fe3ee9bffc852d0f4dbd3b5f9b882c3dce13b73290625d7ea3ccfd43aa2036  $tmp/mongod" | sha256sum -c -
    chmod 755 "$tmp/mongod"
  else
    docker build --target binary --build-arg MONGO="$mongo" -o "$tmp" .github/qa
  fi
  id=$(docker run -d "${opts[@]}" -v "$tmp/mongod:/usr/local/bin/mongod:ro" \
    --tmpfs /tmp:exec,size=4g --tmpfs /var/lib/mysql:size=300m \
    --tmpfs /var/lib/apt/lists:size=256m --tmpfs /var/cache/apt:size=400m \
    ubuntu:24.04 sleep infinity)
  docker exec "$id" apt-get update
  docker exec -i -e DEBIAN_FRONTEND=noninteractive "$id" \
    xargs apt-get install --no-install-recommends -y < .github/qa/packages.txt
  docker network disconnect bridge "$id"
else
  docker build --build-arg MONGO="$mongo" -t akd-qa .github/qa
  id=$(docker run -d "${opts[@]}" --network none akd-qa sleep infinity)
fi
bash .github/qa/run-container.sh "$id" "$base" "$out"
