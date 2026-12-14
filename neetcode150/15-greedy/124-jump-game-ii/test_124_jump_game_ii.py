"""Autotests for 124. Jump Game II, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'jump'
SPEC = {}
CASES = [([[2, 4, 1, 1, 1, 1]], 2), ([[2, 1, 2, 1, 0]], 2)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[0]], 0),
 ('one-jump', [[5, 1, 1]], 1),
 ('all-ones', [[1, 1, 1, 1]], 3),
 ('classic', [[2, 3, 1, 1, 4]], 2),
 ('classic-2', [[2, 3, 0, 1, 4]], 2),
 ('random1', [[2]], 0),
 ('random2', [[3, 4, 1]], 1),
 ('random3', [[2, 3, 2, 4, 3, 3, 2, 4, 0, 3, 4, 0]], 4),
 ('random4', [[3, 0, 1, 1, 3, 1, 2, 2, 0]], 4),
 ('random5', [[4, 4, 0, 3, 3, 1, 3, 2]], 2),
 ('random6', [[1, 2, 3, 4, 2, 3, 4, 2, 3, 0, 4]], 4),
 ('random7', [[4, 3, 4, 4, 4, 4, 3, 3]], 2),
 ('random8', [[4, 0, 3, 0, 1, 0]], 2),
 ('random9', [[3, 2, 4, 3, 0, 3, 0, 4, 0, 3, 0]], 4),
 ('random10', [[3, 4, 4, 4, 2, 2]], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [[1] * 10000], 9999),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
