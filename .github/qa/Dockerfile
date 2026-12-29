ARG MONGO
FROM ${MONGO} AS mongo
FROM ubuntu:24.04
RUN --mount=from=mongo,source=/usr/bin/mongod,target=/tmp/mongod cp /tmp/mongod /usr/local/bin/mongod && mkdir /evidence && chown ubuntu /evidence && apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y \
    build-essential binutils libgmp-dev python3 git nodejs ca-certificates \
    libpcre2-8-0 libssl3t64 libcurl4t64 libsqlite3-0 libpq5 libmariadb3 \
    libmongoc-1.0-0t64 libhiredis1.1.0 libpng16-16t64 libturbojpeg \
    openssl postgresql mariadb-server redis-server && rm -rf /var/lib/apt/lists/*
ENV AKD_MONGOD=/usr/local/bin/mongod LC_ALL=C PYTHONUTF8=1
USER ubuntu
