#!/bin/sh
set -eu
cd "$(dirname "$0")"
export AKDLANG_LANG=C # the tests check the reference texts
python3 qa/test-memory.py "$@"
