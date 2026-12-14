"""Autotests for 033. Median of Two Sorted Arrays, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findMedianSortedArrays'
SPEC = {'mode': 'float'}
CASES = [([[1, 2], [3]], 2.0), ([[1, 3], [2, 4]], 2.5)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('first-empty', [[], [1]], 1.0),
 ('second-empty', [[2, 3], []], 2.5),
 ('first-empty-even', [[], [1, 2, 3, 4]], 2.5),
 ('disjoint', [[1, 2], [10, 20]], 6.0),
 ('interleaved', [[1, 3, 5], [2, 4, 6]], 3.5),
 ('duplicates', [[1, 1], [1, 1]], 1.0),
 ('negatives', [[-5, -3], [-4]], -4.0),
 ('uneven', [[1], [2, 3, 4, 5, 6, 7]], 4.0),
 ('random1', [[-16, -3, 9], [-6]], -4.5),
 ('random2', [[], [-17, -14, -11, -10, -10, 4, 5]], -10.0),
 ('random3', [[4, 10], [20]], 10.0),
 ('random4', [[-18, -1, 3, 5, 9, 17, 20], [0]], 4.0),
 ('random5', [[-10, -2, 9, 15], []], 3.5),
 ('random6', [[-17], [-20, -19, 2, 14]], -17.0),
 ('random7', [[-17, -7, 3, 5, 19], [-18, -15, 2, 14, 17]], 2.5),
 ('random8', [[-9, -9, -2, 13], [-17, 7, 8, 17, 19]], 7.0),
 ('random9', [[], [-9, -4, -4, 3, 14]], -4.0),
 ('random10', [[3, 16], [-20, -13, -12, -6, -3, 12]], -4.5)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
