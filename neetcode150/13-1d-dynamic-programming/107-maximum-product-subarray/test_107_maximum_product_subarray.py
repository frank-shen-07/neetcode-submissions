"""Autotests for 107. Maximum Product Subarray, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'maxProduct'
SPEC = {}
CASES = [([[2, 4, -3, 5]], 8), ([[-3, 0, -2]], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-negative', [[-2]], -2),
 ('two-negatives', [[-2, -3]], 6),
 ('zero-splits', [[-2, 0, -1]], 0),
 ('all-zero', [[0, 0]], 0),
 ('odd-negatives', [[-1, -2, -3]], 6),
 ('classic', [[2, 3, -2, 4]], 6),
 ('negative-then-big', [[-2, 3, -4]], 24),
 ('random1', [[-2, 2, 1, 4, -2, 2, -3, -4, 1, 0, 2]], 768),
 ('random2', [[-2, 0, -2, 3, 2, -2, -3, 1, -3, 2, -4]], 864),
 ('random3', [[-2, 3, 2, -3, -1, -1, 0, 2, 4, 1, -2, 2]], 36),
 ('random4', [[-4, 0, 0]], 0),
 ('random5', [[0, -4, -3, 0, 0, 1]], 12),
 ('random6', [[2, 4, -2, 2]], 8),
 ('random7', [[1, 0, -2, -4, 4, 4, 3]], 384),
 ('random8', [[2, 0, 2, 0, 2, 1]], 2),
 ('random9', [[0, -2, 4, -3, -2, 4, -2, -4]], 768),
 ('random10', [[-3, 1, 4, 3, 0, -3, -1]], 12)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
