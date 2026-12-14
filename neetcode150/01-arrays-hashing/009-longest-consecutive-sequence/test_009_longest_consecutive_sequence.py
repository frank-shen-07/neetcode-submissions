"""Autotests for 009. Longest Consecutive Sequence, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'longestConsecutive'
SPEC = {}
CASES = [([[2, 20, 4, 10, 3, 4, 5]], 4), ([[0, 3, 2, 5, 4, 6, 1, 1]], 7)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty', [[]], 0),
 ('single', [[7]], 1),
 ('duplicates', [[1, 2, 2, 3]], 3),
 ('negatives', [[-3, -2, -1, 5]], 3),
 ('no-run', [[10, 20, 30]], 1),
 ('unsorted-run', [[5, 1, 3, 2, 4]], 5),
 ('all-same', [[2, 2, 2]], 1),
 ('two-runs', [[1, 2, 3, 10, 11, 12, 13]], 4),
 ('big-values', [[1000000000, 999999999, -1000000000]], 2),
 ('random1', [[-10, 5, -8, 6, 5]], 2),
 ('random2', [[6, -3, -4, -2, -8]], 3),
 ('random3', [[-4]], 1),
 ('random4', [[8, -8, 5, -5, 6, -7]], 2),
 ('random5', [[0, 4, -10, 6, -6, 9, 1, 10, -6, -6, 10, 4, -4, 3, -10, -5, 4, 4]], 3),
 ('random6', [[-1, -2, -4, 3, 1, 0, 0, -9, 4]], 4),
 ('random7', [[-2, 0, -4, -6, -6, 7, 0, 0, -8, -10, -3, 4, 3, -1, -4, -4, 7]], 5),
 ('random8', [[-7, 6, 6, 1, -2, -6, 2, 7]], 2),
 ('random9', [[]], 0),
 ('random10', [[-1, 0, 4, -6, -6, -5, 2, 0, 9, 9, 2, -3, -3]], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [list(range(100000, 0, -1))], 100000),
    ('large2', lambda: [rand_ints(100000, -10**9, 10**9, 9)], 2),
    ('large3', lambda: [list(range(0, 200000, 2)) + list(range(1, 50001, 2))], 50001),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
