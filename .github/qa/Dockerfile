ARG MONGO
FROM ${MONGO} AS mongo
FROM scratch AS binary
COPY --from=mongo /usr/bin/mongod /mongod
FROM ubuntu:24.04
RUN --mount=from=binary,source=/mongod,target=/tmp/mongod \
    --mount=type=bind,source=packages.txt,target=/tmp/packages.txt \
    cp /tmp/mongod /usr/local/bin/mongod && apt-get update && \
    DEBIAN_FRONTEND=noninteractive xargs apt-get install -y --no-install-recommends < /tmp/packages.txt && \
    rm -rf /var/lib/apt/lists/*
USER ubuntu
