ARG MONGO
FROM ${MONGO} AS mongo
FROM ubuntu:24.04
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y \
    build-essential binutils libgmp-dev python3 git nodejs ca-certificates \
    libpcre2-8-0 libssl3t64 libcurl4t64 libsqlite3-0 libpq5 libmariadb3 \
    libmongoc-1.0-0t64 libhiredis1.1.0 libpng16-16t64 libturbojpeg \
    openssl postgresql mariadb-server redis-server && rm -rf /var/lib/apt/lists/*
COPY --from=mongo /usr/bin/mongod /usr/local/bin/mongod
ENV AKD_MONGOD=/usr/local/bin/mongod LC_ALL=C PYTHONUTF8=1
RUN mongod --version && mkdir /evidence && chown ubuntu /evidence
USER ubuntu
WORKDIR /src
