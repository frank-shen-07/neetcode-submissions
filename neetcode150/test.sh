#!/usr/bin/env bash
# Runs the autotests with the venv in neetcode150/.venv, setting it up first if needed.
# Any arguments go straight to pytest, for example:
#   ./test.sh 01-arrays-hashing/001-duplicate-integer
#   ./test.sh -m "not large"
set -euo pipefail

cd "$(dirname "$0")"
if [ ! -x .venv/bin/python ]; then
  ./setup.sh
fi
exec .venv/bin/python -m pytest "$@"
