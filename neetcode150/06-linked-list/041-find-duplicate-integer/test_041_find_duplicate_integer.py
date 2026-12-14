"""Autotests for 041. Find the Duplicate Number, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findDuplicate'
SPEC = {}
CASES = [([[1, 2, 3, 2, 2]], 2), ([[1, 2, 3, 4, 4]], 4)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('smallest', [[1, 1]], 1),
 ('dup-is-n', [[3, 1, 3, 2]], 3),
 ('all-same', [[2, 2, 2, 2, 2]], 2),
 ('dup-is-one', [[1, 3, 4, 2, 1]], 1),
 ('classic', [[3, 1, 3, 4, 2]], 3),
 ('random1', [[3, 3, 3, 5, 3, 3, 3, 4, 3]], 3),
 ('random2', [[2, 8, 3, 7, 2, 2, 6, 2, 1]], 2),
 ('random3', [[7, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]], 4),
 ('random4', [[1, 3, 2, 2, 7, 6, 2, 2]], 2),
 ('random5', [[6, 10, 1, 6, 7, 5, 9, 6, 8, 3, 2]], 6),
 ('random6', [[1, 4, 5, 4, 3, 2, 4, 6]], 4),
 ('random7', [[3, 1, 2, 6, 4, 2, 2, 7]], 2),
 ('random8', [[6, 3, 3, 1, 5, 4, 2]], 3),
 ('random9', [[2, 1, 9, 7, 7, 7, 4, 5, 3, 7]], 7),
 ('random10', [[2, 1, 2, 3]], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [list(range(1, 50001)) + [31337]], 31337),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
