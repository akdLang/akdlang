#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 qa/test-memory.py "$@"
