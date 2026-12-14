"""Autotests for 028. Search a 2D Matrix, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'searchMatrix'
SPEC = {}
CASES = [([[[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 10], True),
 ([[[1, 2, 4, 8], [10, 11, 12, 13], [14, 20, 30, 40]], 15], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-found', [[[1]], 1], True),
 ('single-missing', [[[1]], 2], False),
 ('one-row', [[[1, 3, 5, 7]], 5], True),
 ('one-column', [[[1], [3], [5]], 4], False),
 ('first', [[[1, 2], [3, 4]], 1], True),
 ('last', [[[1, 2], [3, 4]], 4], True),
 ('below', [[[1, 2], [3, 4]], 0], False),
 ('above', [[[1, 2], [3, 4]], 5], False),
 ('between-rows', [[[1, 3], [10, 12]], 5], False),
 ('random1', [[[-19, -13, -8, -4], [2, 4, 9, 14], [20, 21, 23, 29], [35, 36, 38, 39]], 2], True),
 ('random2', [[[23]], 23], True),
 ('random3', [[[2, 19]], 2], True),
 ('random4', [[[1], [4], [12]], -10], False),
 ('random5', [[[-18, -15, -3, 7], [14, 24, 27, 36]], 14], True),
 ('random6', [[[-17, -14, -9, 3], [9, 19, 28, 31]], -14], True),
 ('random7', [[[-16, -14], [-7, -3], [-1, 10], [12, 16]], 16], True),
 ('random8', [[[-1, 13]], -1], True),
 ('random9', [[[-16], [6], [22], [27]], -16], True),
 ('random10', [[[32]], -17], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
