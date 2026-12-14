"""Autotests for 007. Products of Array Except Self, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'productExceptSelf'
SPEC = {}
CASES = [([[1, 2, 4, 6]], [48, 24, 12, 8]), ([[-1, 0, 1, 2, 3]], [0, -6, 0, 0, 0])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('two-elements', [[2, 3]], [3, 2]),
 ('one-zero', [[1, 0, 3]], [0, 3, 0]),
 ('two-zeros', [[0, 4, 0]], [0, 0, 0]),
 ('negatives', [[-1, -2, -3]], [6, 3, 2]),
 ('all-ones', [[1, 1, 1, 1]], [1, 1, 1, 1]),
 ('zero-first', [[0, 1, 2, 3]], [6, 0, 0, 0]),
 ('mixed-signs', [[-2, 5, -3, 4]], [-60, 24, -40, 30]),
 ('minus-one', [[-1, 1, -1, 1]], [-1, 1, -1, 1]),
 ('random1', [[4, -3]], [-3, 4]),
 ('random2', [[-3, -2, 3, -5, 5, -2]], [-300, -450, 300, -180, 180, -450]),
 ('random3',
  [[-5, 2, 4, -1, 4, -5, -5, 1, -2, -2]],
  [-3200, 8000, 4000, -16000, 4000, -3200, -3200, 16000, -8000, -8000]),
 ('random4', [[-4, 5, 5]], [25, -20, -20]),
 ('random5', [[-1, 5]], [5, -1]),
 ('random6', [[-1, -1, -2, 5, -5, 0, 4, 0]], [0, 0, 0, 0, 0, 0, 0, 0]),
 ('random7', [[-2, -5, -5]], [25, 10, 10]),
 ('random8', [[-4, 2, 1, -1, 1, -1, -5, 1, -1]], [10, -20, -40, 40, -40, 40, 8, -40, 40]),
 ('random9', [[-3, -2, -5, 3, 2, 2, 4, -3]], [-1440, -2160, -864, 1440, 2160, 2160, 1080, -1440]),
 ('random10', [[-2, -4, -2, -4, 0, 0, 0, -5, -3]], [0, 0, 0, 0, 0, 0, 0, 0, 0])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
