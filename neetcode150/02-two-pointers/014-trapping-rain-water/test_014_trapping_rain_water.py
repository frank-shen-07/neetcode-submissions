"""Autotests for 014. Trapping Rain Water, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'trap'
SPEC = {}
CASES = [([[0, 2, 0, 3, 1, 0, 1, 3, 2, 1]], 9)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[5]], 0),
 ('two', [[3, 3]], 0),
 ('flat', [[2, 2, 2]], 0),
 ('increasing', [[1, 2, 3, 4]], 0),
 ('valley', [[3, 0, 3]], 3),
 ('decreasing', [[4, 3, 2, 1]], 0),
 ('w-shape', [[4, 1, 3, 1, 4]], 7),
 ('zeros-at-ends', [[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]], 6),
 ('tall-walls', [[5, 0, 0, 0, 5]], 15),
 ('random1', [[0, 3, 4, 0, 6, 6, 2, 7, 8]], 8),
 ('random2', [[4, 6, 7, 1, 0, 3, 2, 3]], 6),
 ('random3', [[2, 5, 8, 5, 8, 8, 3, 2, 3]], 4),
 ('random4', [[4]], 0),
 ('random5', [[7, 5, 8, 6, 1, 0, 5, 8]], 22),
 ('random6', [[2, 3, 7, 1, 3, 8, 8, 3, 1, 1, 7, 6, 1, 7]], 33),
 ('random7', [[0, 7, 3, 0]], 0),
 ('random8', [[4, 1, 6, 2, 5, 0, 2, 1, 7, 0, 8, 4, 0, 5, 8]], 45),
 ('random9', [[2]], 0),
 ('random10', [[8, 5, 0, 2, 6, 3, 5, 3, 1, 0, 1, 0]], 14)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(100000, 0, 1000, 14)], 49885936),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
