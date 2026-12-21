#!/usr/bin/env bash
# Runs the autotests with plain python3 and the pytest bundled in _vendor/. No setup needed.
# Any arguments go straight to pytest, for example:
#   ./test.sh 01-arrays-hashing/001-duplicate-integer
#   ./test.sh -m "not large"
set -euo pipefail

cd "$(dirname "$0")"
for candidate in python3 python; do
  if command -v "$candidate" >/dev/null 2>&1 &&
     "$candidate" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' 2>/dev/null; then
    exec "$candidate" run_tests.py "$@"
  fi
done
echo "Python 3.9 or newer is needed. Install it from https://www.python.org/downloads/ and run this again." >&2
exit 1
