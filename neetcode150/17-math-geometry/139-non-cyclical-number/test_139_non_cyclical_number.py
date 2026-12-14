"""Autotests for 139. Non-Cyclical Number, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isHappy'
SPEC = {}
CASES = [([100], True), ([101], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('one', [1], True),
 ('seven', [7], True),
 ('two', [2], False),
 ('nineteen', [19], True),
 ('big', [2147483647], False),
 ('four-loop', [4], False),
 ('random1', [917], False),
 ('random2', [117], False),
 ('random3', [494], False),
 ('random4', [153], False),
 ('random5', [240], False),
 ('random6', [932], True),
 ('random7', [980], False),
 ('random8', [594], False),
 ('random9', [96], False),
 ('random10', [222], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
