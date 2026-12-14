"""Autotests for 029. Koko Eating Bananas, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, rand_ints, run_solution

METHOD = 'minEatingSpeed'
SPEC = {}
CASES = [([[1, 4, 3, 2], 9], 2), ([[25, 10, 23, 4], 4], 25)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('one-pile-one-hour', [[10], 1], 10),
 ('one-pile-many-hours', [[10], 10], 1),
 ('h-equals-n', [[3, 6, 7, 11], 4], 11),
 ('lots-of-time', [[3, 6, 7, 11], 100], 1),
 ('classic', [[3, 6, 7, 11], 8], 4),
 ('all-ones', [[1, 1, 1], 3], 1),
 ('huge-pile', [[1000000000], 2], 500000000),
 ('big-piles', [[1000000000, 1000000000], 3], 1000000000),
 ('random1', [[23, 20, 17, 6, 24], 22], 5),
 ('random2', [[29, 9, 25, 13, 12, 27, 4], 15], 10),
 ('random3', [[9, 14, 22, 18, 16, 11], 22], 5),
 ('random4', [[23, 4, 29, 16, 7, 1, 23, 9], 8], 29),
 ('random5', [[11], 5], 3),
 ('random6', [[29], 5], 6),
 ('random7', [[17, 11, 28, 5, 7, 5], 24], 4),
 ('random8', [[30, 3, 9, 12, 3], 22], 3),
 ('random9', [[29], 4], 8),
 ('random10', [[12, 3, 30, 1], 29], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# Big inputs, built the same way on every run, to check your solution is fast enough.
LARGE_CASES = [
    ('large1', lambda: [rand_ints(10000, 1, 10**9, 29), 1000000], 4755289),
]


@pytest.mark.large
@pytest.mark.parametrize("make_args, expected", [c[1:] for c in LARGE_CASES], ids=[c[0] for c in LARGE_CASES])
def test_large(make_args, expected):
    run_solution(load_solution(__file__), METHOD, make_args(), expected, SPEC)
