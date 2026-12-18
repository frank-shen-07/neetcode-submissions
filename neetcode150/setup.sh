#!/usr/bin/env bash
# Builds a virtual environment in neetcode150/.venv and installs pytest into it.
# Run it once from anywhere:  ./setup.sh   (or: bash neetcode150/setup.sh)
set -euo pipefail

cd "$(dirname "$0")"

PYTHON=""
for candidate in python3 python; do
  if command -v "$candidate" >/dev/null 2>&1 &&
     "$candidate" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)' 2>/dev/null; then
    PYTHON="$candidate"
    break
  fi
done
if [ -z "$PYTHON" ]; then
  echo "Python 3.8 or newer is needed. Install it from https://www.python.org/downloads/ and run this again." >&2
  exit 1
fi

if [ ! -x .venv/bin/python ]; then
  echo "Creating .venv with $("$PYTHON" --version) ..."
  "$PYTHON" -m venv .venv
fi

.venv/bin/python -m pip install --quiet --upgrade pip
.venv/bin/python -m pip install --quiet -r requirements.txt
# Lets the venv's Python import nc_support from anywhere, so a solution.py can be run on its own.
.venv/bin/python -c 'import os, sysconfig; open(os.path.join(sysconfig.get_paths()["purelib"], "neetcode150.pth"), "w").write(os.getcwd() + "\n")'

echo
echo "Done. From this folder you can now run:"
echo "  ./test.sh                                        # every problem"
echo "  ./test.sh 01-arrays-hashing/001-duplicate-integer   # one problem"
echo "or activate the venv first with:  source .venv/bin/activate   then use pytest"
