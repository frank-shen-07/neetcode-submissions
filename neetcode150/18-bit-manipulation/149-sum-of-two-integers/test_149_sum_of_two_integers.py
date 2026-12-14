"""Autotests for 149. Sum of Two Integers, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'getSum'
SPEC = {}
CASES = [([1, 1], 2), ([4, 7], 11)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('zeros', [0, 0], 0),
 ('negative-and-positive', [-1, 1], 0),
 ('both-negative', [-7, -8], -15),
 ('max-values', [1000, 1000], 2000),
 ('min-values', [-1000, -1000], -2000),
 ('negative-result', [3, -10], -7),
 ('positive-result', [-3, 10], 7),
 ('random1', [169, -529], -360),
 ('random2', [534, -254], 280),
 ('random3', [-304, 713], 409),
 ('random4', [22, -301], -279),
 ('random5', [-442, -3], -445),
 ('random6', [-898, -814], -1712),
 ('random7', [324, 846], 1170),
 ('random8', [431, 988], 1419),
 ('random9', [-671, -706], -1377),
 ('random10', [233, -152], 81)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
