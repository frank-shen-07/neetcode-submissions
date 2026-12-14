"""Autotests for 140. Plus One, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'plusOne'
SPEC = {}
CASES = [([[1, 2, 3, 4]], [1, 2, 3, 5]), ([[9, 9, 9]], [1, 0, 0, 0])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('zero', [[0]], [1]),
 ('nine', [[9]], [1, 0]),
 ('trailing-nines', [[1, 9, 9]], [2, 0, 0]),
 ('no-carry', [[4, 3, 2, 1]], [4, 3, 2, 2]),
 ('long',
  [[9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9]],
  [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]),
 ('middle-nine', [[1, 9, 0]], [1, 9, 1]),
 ('random1', [[6, 8, 8]], [6, 8, 9]),
 ('random2', [[5, 6, 1, 8, 4]], [5, 6, 1, 8, 5]),
 ('random3', [[3, 6, 5, 0]], [3, 6, 5, 1]),
 ('random4', [[3, 8, 9, 6]], [3, 8, 9, 7]),
 ('random5', [[6, 0, 3, 8, 3, 4, 8, 7, 4, 5]], [6, 0, 3, 8, 3, 4, 8, 7, 4, 6]),
 ('random6', [[2, 9, 2, 2, 4, 7, 3, 3, 3, 7]], [2, 9, 2, 2, 4, 7, 3, 3, 3, 8]),
 ('random7', [[6]], [7]),
 ('random8', [[2, 8, 6, 4, 0, 8]], [2, 8, 6, 4, 0, 9]),
 ('random9', [[4, 4, 3, 4, 9, 0, 3, 7, 6, 3]], [4, 4, 3, 4, 9, 0, 3, 7, 6, 4]),
 ('random10', [[7, 4, 0, 0]], [7, 4, 0, 1])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
