"""Runs the autotests with the copy of pytest bundled in _vendor/, so nothing needs installing.

    python3 run_tests.py                                         # every problem
    python3 run_tests.py 01-arrays-hashing/001-duplicate-integer # one problem
    python3 run_tests.py -m "not large"                          # skip the big inputs

Any arguments go straight to pytest. Needs Python 3.9 or newer.
"""
import os
import sys

if sys.version_info < (3, 9):
    sys.exit("Python 3.9 or newer is needed. Install it from https://www.python.org/downloads/")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "_vendor"), HERE]
# Ignore pytest plugins installed elsewhere on the computer, so they can't clash with this copy.
os.environ.setdefault("PYTEST_DISABLE_PLUGIN_AUTOLOAD", "1")

import pytest  # noqa: E402  (the bundled copy)

args = sys.argv[1:]
if not any(os.path.exists(a.split("::")[0]) for a in args if not a.startswith("-")):
    args.append(HERE)  # no test path given: run everything in this folder
sys.exit(pytest.main(args))
