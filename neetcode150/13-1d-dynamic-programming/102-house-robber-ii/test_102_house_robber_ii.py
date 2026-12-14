"""Autotests for 102. House Robber II, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'rob'
SPEC = {}
CASES = [([[3, 4, 3]], 4), ([[2, 9, 8, 3, 6]], 15)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[5]], 5),
 ('two', [[1, 9]], 9),
 ('three', [[2, 3, 2]], 3),
 ('all-zero', [[0, 0, 0, 0]], 0),
 ('ends-big', [[9, 1, 1, 9]], 10),
 ('classic', [[1, 2, 3, 1]], 4),
 ('random1', [[11, 4, 20, 19, 16, 13, 13, 5, 6, 9, 5, 8]], 71),
 ('random2', [[19, 17, 14, 9, 15, 2, 8, 3, 9, 18, 6]], 74),
 ('random3', [[3, 1]], 3),
 ('random4', [[19]], 19),
 ('random5', [[9, 20, 7, 6, 18, 16, 13, 15, 1]], 57),
 ('random6', [[11, 16, 5, 17, 14, 0, 3, 17, 4, 3]], 53),
 ('random7', [[19, 1, 3, 9, 9, 11, 7, 4, 10]], 43),
 ('random8', [[13]], 13),
 ('random9', [[9, 17, 2, 11, 2, 17, 16, 5, 9, 6, 4, 10]], 66),
 ('random10', [[8]], 8)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
