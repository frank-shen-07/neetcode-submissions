"""Autotests for 120. Burst Balloons, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'maxCoins'
SPEC = {}
CASES = [([[4, 2, 3, 7]], 143)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[5]], 5),
 ('two', [[1, 5]], 10),
 ('zeros', [[0, 0, 0]], 0),
 ('with-zero', [[3, 0, 3]], 12),
 ('classic', [[3, 1, 5, 8]], 167),
 ('random1', [[1, 7, 0, 0, 2]], 28),
 ('random2', [[4, 9, 2, 7, 2]], 446),
 ('random3', [[3, 3, 6, 7]], 217),
 ('random4', [[4, 0, 4, 8, 7, 9]], 981),
 ('random5', [[2, 5, 3, 9, 1, 8, 9]], 1377),
 ('random6', [[2, 3]], 9),
 ('random7', [[1, 9]], 18),
 ('random8', [[0, 1, 0, 4, 8, 3]], 116),
 ('random9', [[3, 5, 9, 8, 4, 1]], 600),
 ('random10', [[3, 1, 5]], 35)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(100, 0, 100, 120)], 38938443),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
