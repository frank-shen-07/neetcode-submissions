"""Autotests for 123. Jump Game, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'canJump'
SPEC = {}
CASES = [([[1, 2, 0, 1, 0]], True), ([[1, 2, 1, 0, 1]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-zero', [[0]], True),
 ('zero-start', [[0, 1]], False),
 ('big-first', [[5, 0, 0, 0, 0]], True),
 ('stuck-at-zero', [[3, 2, 1, 0, 4]], False),
 ('classic', [[2, 3, 1, 1, 4]], True),
 ('random1', [[2, 0, 0, 3, 2]], False),
 ('random2', [[0]], True),
 ('random3', [[3, 0, 0]], True),
 ('random4', [[2, 3, 3, 2]], True),
 ('random5', [[1, 3, 0, 3, 0, 2, 3]], True),
 ('random6', [[2, 2, 3, 3, 2, 1, 0, 0]], False),
 ('random7', [[0, 2, 1, 1, 3]], False),
 ('random8', [[2, 2, 3, 1, 1, 1, 2]], True),
 ('random9', [[0, 1, 0]], False),
 ('random10', [[1, 0, 3, 0, 1, 3, 3]], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [[1] * 100000], True),
    ('large2', lambda: [[2] * 50000 + [0, 0, 0] + [1] * 10], False),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
