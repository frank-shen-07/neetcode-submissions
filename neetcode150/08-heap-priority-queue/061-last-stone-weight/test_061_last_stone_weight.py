"""Autotests for 061. Last Stone Weight, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'lastStoneWeight'
SPEC = {}
CASES = [([[2, 3, 6, 2, 4]], 1), ([[1, 2]], 1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[5]], 5),
 ('two-equal', [[3, 3]], 0),
 ('all-cancel', [[2, 2, 4, 4]], 0),
 ('one-big', [[10, 1, 1, 1]], 7),
 ('classic', [[2, 7, 4, 1, 8, 1]], 1),
 ('random1', [[11, 11, 5, 13, 12, 18, 4, 1, 13]], 2),
 ('random2', [[12, 12, 14]], 10),
 ('random3', [[10, 18, 9, 11, 15, 20, 12, 3]], 0),
 ('random4', [[15, 15]], 0),
 ('random5', [[2, 9, 17, 8, 5, 4, 13, 12]], 2),
 ('random6', [[15]], 15),
 ('random7', [[12]], 12),
 ('random8', [[11, 17, 14, 6, 10, 20, 2, 18, 10, 5, 14]], 1),
 ('random9', [[10, 15, 9, 4, 19, 4, 16, 20, 3, 16]], 0),
 ('random10', [[7, 15, 17, 3, 16, 5, 12, 5, 18, 9]], 1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
