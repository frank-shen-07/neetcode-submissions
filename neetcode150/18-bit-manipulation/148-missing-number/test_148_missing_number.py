"""Autotests for 148. Missing Number, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'missingNumber'
SPEC = {}
CASES = [([[1, 2, 3]], 0), ([[0, 2]], 1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('missing-zero', [[1]], 0),
 ('missing-one', [[0]], 1),
 ('missing-last', [[0, 1, 2, 3]], 4),
 ('missing-first', [[3, 2, 1]], 0),
 ('classic', [[9, 6, 4, 2, 3, 5, 7, 0, 1]], 8),
 ('random1', [[0, 8, 7, 1, 6, 4, 3, 2]], 5),
 ('random2', [[6, 7, 3, 4, 0, 8, 1, 2, 9]], 5),
 ('random3', [[1]], 0),
 ('random4', [[8, 0, 3, 6, 2, 1, 10, 9, 4, 14, 13, 5, 15, 7, 12]], 11),
 ('random5', [[4, 0, 1, 3, 2, 6]], 5),
 ('random6', [[3, 9, 11, 10, 13, 0, 5, 12, 1, 4, 2, 6, 7]], 8),
 ('random7', [[3, 7, 0, 5, 2, 1, 6]], 4),
 ('random8', [[10, 5, 3, 6, 0, 9, 11, 1, 2, 4, 7]], 8),
 ('random9', [[3, 2, 6, 1, 4, 5]], 0),
 ('random10', [[3, 0, 2, 4, 7, 1, 6]], 5)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [list(range(100000))], 100000),
    ('large2', lambda: [list(range(50000)) + list(range(50001, 100001))], 50000),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
