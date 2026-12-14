"""Autotests for 001. Contains Duplicate, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'hasDuplicate'
SPEC = {}
CASES = [([[1, 2, 3, 3]], True), ([[1, 2, 3, 4]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty', [[]], False),
 ('single', [[5]], False),
 ('two-same', [[7, 7]], True),
 ('two-diff', [[7, 8]], False),
 ('negatives-dup', [[-1, -2, -3, -1]], True),
 ('zeros', [[0, 0]], True),
 ('dup-at-ends', [[9, 1, 2, 3, 9]], True),
 ('big-values', [[1000000000, -1000000000, 999999999]], False),
 ('all-same', [[4, 4, 4, 4, 4, 4]], True),
 ('random1', [[-17, -8, -15, 15, 4, -10, 6, 3, 16, 5, 16, -8, 18]], True),
 ('random2', [[-17, -19, 11, 19, -8, 12, 19, -11, -19, 16, -14, 20, 6, -12, -14]], True),
 ('random3', [[-4, 7, 17, -16, 14, 15, 5, -15, -1, 2, -10, 5, -18, -11]], True),
 ('random4', [[-14, 18, -7, -20, 7, 17, 1, -8, -12, 14, 8, -7, 16, -18]], True),
 ('random5', [[3]], False),
 ('random6', [[-9, -13, 2, 13, -7, -18, 19]], False),
 ('random7', [[-6, 13]], False),
 ('random8', [[3, 10, -19, 8, -17, -12, -11, -13, 10, -4]], True),
 ('random9', [[-14, -19, -6, -13, 11]], False),
 ('random10', [[15, 13, 3, -14]], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [list(range(100000))], False),
    ('large2', lambda: [list(range(50000)) + [49999]], True),
    ('large3', lambda: [rand_ints(100000, -10**9, 10**9, 1)], True),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
