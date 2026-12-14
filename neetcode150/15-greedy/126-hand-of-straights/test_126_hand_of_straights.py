"""Autotests for 126. Hand of Straights, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isNStraightHand'
SPEC = {}
CASES = [([[1, 2, 4, 2, 3, 5, 3, 4], 4], True), ([[1, 2, 3, 3, 4, 5, 6, 7], 4], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('group-of-one', [[5, 1, 3], 1], True),
 ('not-divisible', [[1, 2, 3, 4], 3], False),
 ('duplicates-ok', [[1, 1, 2, 2, 3, 3], 3], True),
 ('gap', [[1, 2, 4, 5], 2], True),
 ('classic', [[1, 2, 3, 6, 2, 3, 4, 7, 8], 3], True),
 ('random1', [[6, 6, 4], 3], False),
 ('random2', [[2, 8, 2, 2, 8, 6, 2, 2, 3, 7, 6, 3], 2], False),
 ('random3', [[8], 1], True),
 ('random4', [[3, 6, 4], 3], False),
 ('random5', [[2, 4, 9, 6, 8, 3, 3, 8, 2, 7, 1, 7], 3], True),
 ('random6', [[4, 8, 7, 6, 9, 5, 8, 5], 2], True),
 ('random7', [[7, 3], 3], False),
 ('random8', [[5, 6, 4, 5], 2], True),
 ('random9', [[2, 1, 9, 8], 2], True),
 ('random10', [[2, 7], 3], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
