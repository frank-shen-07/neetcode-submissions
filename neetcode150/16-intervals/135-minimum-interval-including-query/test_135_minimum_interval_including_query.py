"""Autotests for 135. Minimum Interval to Include Each Query, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'minInterval'
SPEC = {}
CASES = [([[[1, 3], [2, 3], [3, 7], [6, 6]], [2, 3, 1, 7, 6, 8]], [2, 2, 3, 5, 1, -1])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('no-cover', [[[5, 6]], [1, 7, 10]], [-1, -1, -1]),
 ('point-interval', [[[3, 3]], [3]], [1]),
 ('nested', [[[1, 10], [4, 5]], [4, 6, 1]], [2, 10, 10]),
 ('repeated-queries', [[[1, 4], [2, 2]], [2, 2, 2]], [1, 1, 1]),
 ('classic', [[[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]], [3, 3, 1, 4]),
 ('random1', [[[4, 14], [6, 18], [6, 17], [8, 15], [10, 16]], [14]], [7]),
 ('random2', [[[15, 17], [12, 17]], [5, 20, 16, 0, 21]], [-1, -1, 3, -1, -1]),
 ('random3', [[[10, 19], [8, 13], [9, 18], [8, 10], [3, 14]], [1]], [-1]),
 ('random4',
  [[[7, 20], [0, 3], [4, 20], [2, 20], [1, 10]], [22, 6, 2, 9, 7, 0]],
  [-1, 10, 4, 10, 10, 4]),
 ('random5', [[[0, 16], [1, 20]], [16]], [17]),
 ('random6', [[[0, 20], [9, 10], [11, 13], [2, 15], [6, 11], [11, 20]], [13, 8, 15]], [3, 6, 10]),
 ('random7', [[[19, 19], [9, 19], [7, 9], [4, 6], [10, 19]], [20, 8, 21, 8]], [-1, 3, -1, 3]),
 ('random8', [[[10, 13], [4, 9], [13, 16], [2, 15], [14, 18], [10, 15]], [4, 4, 12]], [6, 6, 4]),
 ('random9', [[[0, 5], [6, 12], [5, 6], [8, 11], [12, 18], [10, 20]], [8, 19, 2]], [4, 11, 6]),
 ('random10', [[[11, 17], [7, 15], [7, 15], [4, 9], [3, 19], [5, 19]], [8, 12]], [6, 7])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
