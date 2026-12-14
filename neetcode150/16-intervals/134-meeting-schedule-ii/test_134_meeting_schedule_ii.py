"""Autotests for 134. Meeting Rooms II, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'minMeetingRooms'
SPEC = {'args': {'0': 'intervals'}}
CASES = [([[[0, 40], [5, 10], [15, 20]]], 2), ([[[4, 9]]], 1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty', [[]], 0),
 ('touching', [[[1, 5], [5, 10]]], 1),
 ('all-overlap', [[[1, 10], [2, 9], [3, 8]]], 3),
 ('same-times', [[[1, 2], [1, 2]]], 2),
 ('chain', [[[1, 3], [2, 4], [3, 5], [4, 6]]], 2),
 ('random1', [[]], 0),
 ('random2', [[[11, 26], [18, 24], [5, 26]]], 3),
 ('random3', [[[18, 26], [20, 24]]], 2),
 ('random4', [[[2, 6], [18, 29], [25, 28], [7, 14], [2, 26]]], 3),
 ('random5', [[[20, 25], [4, 25], [18, 21], [17, 26], [5, 12], [6, 26], [3, 25], [27, 29]]], 6),
 ('random6', [[[13, 16], [13, 18], [2, 19], [3, 21], [9, 24], [12, 13]]], 5),
 ('random7', [[[11, 14], [23, 25], [3, 23], [9, 15], [15, 19], [1, 14], [1, 27]]], 5),
 ('random8', [[[12, 21], [5, 27], [5, 13], [18, 23]]], 3),
 ('random9', [[[14, 21], [12, 22], [10, 22], [6, 10], [5, 8], [9, 10], [0, 2], [14, 24]]], 4),
 ('random10', [[[6, 12], [21, 25], [15, 22], [1, 25], [18, 24], [20, 29], [2, 9]]], 5)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [[[s, s + 50] for s in rand_ints(10000, 0, 100000, 134)]], 16),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
