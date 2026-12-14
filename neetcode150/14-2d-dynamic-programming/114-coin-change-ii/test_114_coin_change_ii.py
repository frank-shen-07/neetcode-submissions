"""Autotests for 114. Coin Change II, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'change'
SPEC = {}
CASES = [([4, [1, 2, 3]], 4), ([7, [2, 4]], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('amount-zero', [0, [7]], 1),
 ('impossible', [3, [2]], 0),
 ('single-coin', [10, [10]], 1),
 ('ones', [5, [1]], 1),
 ('classic', [5, [1, 2, 5]], 4),
 ('random1', [16, [8, 11, 9]], 1),
 ('random2', [13, [4]], 0),
 ('random3', [20, [7, 6, 10, 5]], 4),
 ('random4', [13, [5, 11]], 0),
 ('random5', [26, [8, 11, 1, 6]], 18),
 ('random6', [15, [10, 7]], 0),
 ('random7', [30, [7, 3]], 2),
 ('random8', [3, [11, 5, 10, 9]], 0),
 ('random9', [27, [8, 4]], 0),
 ('random10', [6, [8, 2, 9]], 1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [500, [1, 2, 5, 10, 20, 50, 100, 200]], 6295434),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
