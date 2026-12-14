"""Autotests for 130. Insert Interval, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'insert'
SPEC = {}
CASES = [([[[1, 3], [4, 6]], [2, 5]], [[1, 6]]),
 ([[[1, 2], [3, 5], [9, 10]], [6, 7]], [[1, 2], [3, 5], [6, 7], [9, 10]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty-list', [[], [5, 7]], [[5, 7]]),
 ('before-all', [[[3, 5], [8, 10]], [0, 1]], [[0, 1], [3, 5], [8, 10]]),
 ('after-all', [[[3, 5], [8, 10]], [11, 12]], [[3, 5], [8, 10], [11, 12]]),
 ('touching', [[[1, 2], [5, 6]], [2, 5]], [[1, 6]]),
 ('covers-all', [[[1, 2], [3, 4], [5, 6]], [0, 10]], [[0, 10]]),
 ('inside-one', [[[1, 10]], [3, 4]], [[1, 10]]),
 ('point-interval', [[[1, 3]], [5, 5]], [[1, 3], [5, 5]]),
 ('random1',
  [[[1, 19], [20, 22], [25, 27], [30, 33], [36, 37]], [23, 34]],
  [[1, 19], [20, 22], [23, 34], [36, 37]]),
 ('random2', [[[10, 12]], [11, 25]], [[10, 25]]),
 ('random3', [[[12, 26]], [7, 35]], [[7, 35]]),
 ('random4', [[[1, 11]], [4, 8]], [[1, 11]]),
 ('random5', [[[0, 5], [10, 12], [13, 14], [27, 33], [34, 36]], [10, 39]], [[0, 5], [10, 39]]),
 ('random6', [[], [31, 34]], [[31, 34]]),
 ('random7', [[[5, 11], [23, 26], [32, 37]], [19, 38]], [[5, 11], [19, 38]]),
 ('random8',
  [[[2, 6], [8, 10], [13, 17], [18, 19], [29, 35]], [2, 7]],
  [[2, 7], [8, 10], [13, 17], [18, 19], [29, 35]]),
 ('random9', [[], [34, 35]], [[34, 35]]),
 ('random10', [[[24, 29]], [2, 12]], [[2, 12], [24, 29]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
