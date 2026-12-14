"""Autotests for 131. Merge Intervals, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Intervals may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'merge'
SPEC = {'mode': 'unordered'}
CASES = [([[[1, 3], [1, 5], [6, 7]]], [[1, 5], [6, 7]]), ([[[1, 2], [2, 3]]], [[1, 3]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[[1, 4]]], [[1, 4]]),
 ('touching', [[[1, 4], [4, 5]]], [[1, 5]]),
 ('contained', [[[1, 10], [2, 3], [4, 5]]], [[1, 10]]),
 ('unsorted', [[[8, 10], [1, 3], [2, 6]]], [[1, 6], [8, 10]]),
 ('points', [[[1, 1], [1, 1], [2, 2]]], [[1, 1], [2, 2]]),
 ('disjoint', [[[1, 2], [5, 6]]], [[1, 2], [5, 6]]),
 ('random1', [[[1, 17]]], [[1, 17]]),
 ('random2', [[[12, 19], [0, 1], [0, 20], [7, 14], [6, 16], [8, 15]]], [[0, 20]]),
 ('random3', [[[10, 12], [7, 13], [1, 12], [1, 1], [10, 18]]], [[1, 18]]),
 ('random4', [[[8, 8], [0, 18], [14, 15], [9, 10], [1, 11], [3, 14], [5, 16]]], [[0, 18]]),
 ('random5', [[[8, 14], [3, 10], [7, 18], [9, 20]]], [[3, 20]]),
 ('random6', [[[10, 18], [10, 17], [10, 11], [1, 15], [4, 13], [12, 12]]], [[1, 18]]),
 ('random7', [[[17, 17], [5, 12], [6, 14], [8, 13], [1, 13]]], [[1, 14], [17, 17]]),
 ('random8', [[[18, 20], [0, 8]]], [[0, 8], [18, 20]]),
 ('random9', [[[9, 13], [5, 9], [14, 16], [0, 7]]], [[0, 13], [14, 16]]),
 ('random10', [[[5, 7], [2, 19], [3, 5], [0, 1]]], [[0, 1], [2, 19]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
