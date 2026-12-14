"""Autotests for 132. Non-overlapping Intervals, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'eraseOverlapIntervals'
SPEC = {}
CASES = [([[[1, 2], [2, 4], [1, 4]]], 1), ([[[1, 2], [2, 4]]], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[[1, 2]]], 0),
 ('all-same', [[[1, 2], [1, 2], [1, 2]]], 2),
 ('touching', [[[1, 2], [2, 3], [3, 4]]], 0),
 ('nested', [[[1, 10], [2, 3], [4, 5]]], 1),
 ('classic', [[[1, 2], [2, 3], [3, 4], [1, 3]]], 1),
 ('random1', [[[1, 5], [9, 14], [5, 12]]], 1),
 ('random2', [[[6, 14], [2, 10], [0, 14], [1, 8], [5, 9], [1, 9], [1, 13]]], 6),
 ('random3', [[[4, 9], [5, 8]]], 1),
 ('random4', [[[0, 8], [4, 13]]], 1),
 ('random5', [[[1, 2], [11, 14], [0, 2], [3, 6], [4, 10], [3, 4], [7, 9]]], 3),
 ('random6', [[[2, 12], [3, 7], [3, 11], [4, 12], [5, 13], [6, 14], [3, 9]]], 6),
 ('random7', [[[5, 13]]], 0),
 ('random8', [[[2, 4], [1, 10], [4, 7], [0, 6], [2, 11], [2, 3]]], 4),
 ('random9', [[[10, 12], [7, 11], [1, 4], [10, 11], [7, 9], [5, 12], [11, 14]]], 3),
 ('random10', [[[3, 11], [9, 11]]], 1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
