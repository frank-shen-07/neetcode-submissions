"""Autotests for 020. Sliding Window Maximum, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'maxSlidingWindow'
SPEC = {}
CASES = [([[1, 2, 1, 0, 4, 2, 6], 3], [2, 2, 4, 4, 6])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('k-one', [[4, -2, 7], 1], [4, -2, 7]),
 ('k-equals-n', [[1, 3, 2], 3], [3]),
 ('single', [[5], 1], [5]),
 ('decreasing', [[9, 8, 7, 6, 5], 2], [9, 8, 7, 6]),
 ('increasing', [[1, 2, 3, 4, 5], 3], [3, 4, 5]),
 ('negatives', [[-7, -8, 7, 5, 7, 1, 6, 0], 4], [7, 7, 7, 7, 7]),
 ('duplicates', [[2, 2, 2, 1, 2], 2], [2, 2, 2, 2]),
 ('random1', [[-10, 4], 2], [4]),
 ('random2', [[-5, -1, -5, 9, -2, 1, 3, 6, 6, -2], 5], [9, 9, 9, 9, 6, 6]),
 ('random3', [[-9, 4, -6, -9, 9, 5, -5], 4], [4, 9, 9, 9]),
 ('random4', [[10, -7, -8, -6, 2, 2, 6, -8, 10, 5], 1], [10, -7, -8, -6, 2, 2, 6, -8, 10, 5]),
 ('random5', [[2, -3, -5, -1, -7, -6, -5], 3], [2, -1, -1, -1, -5]),
 ('random6', [[-2, 1, -9, 7], 3], [1, 7]),
 ('random7', [[-8, 0, 6, -6], 4], [6]),
 ('random8', [[-8, -4, 6], 2], [-4, 6]),
 ('random9', [[7, -10, -5, -1, -1, -7, 1], 6], [7, 1]),
 ('random10', [[-4, -7, 9, -7, 7, -5], 6], [9])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
