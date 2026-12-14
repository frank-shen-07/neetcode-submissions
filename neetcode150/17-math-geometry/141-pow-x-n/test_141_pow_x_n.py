"""Autotests for 141. Pow(x, n), built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'myPow'
SPEC = {'mode': 'float'}
CASES = [([2.0, 5], 32.0), ([1.1, 10], 2.59374), ([2.0, -3], 0.125)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('n-zero', [5.0, 0], 1.0),
 ('x-one', [1.0, 1000], 1.0),
 ('x-minus-one-even', [-1.0, 1000], 1.0),
 ('x-minus-one-odd', [-1.0, 999], -1.0),
 ('negative-x', [-2.0, 3], -8.0),
 ('negative-n', [2.0, -2], 0.25),
 ('x-zero', [0.0, 5], 0.0),
 ('fraction', [0.5, 4], 0.0625),
 ('big-n-small-result', [1.00001, 1000], 1.010050116582064),
 ('random1', [-0.58, -7], -45.29017982537004),
 ('random2', [-0.36, -8], 3544.7041512174656),
 ('random3', [-0.33, 8], 0.00014064086182410005),
 ('random4', [1.08, 8], 1.8509302102818825),
 ('random5', [1.84, -1], 0.5434782608695652),
 ('random6', [0.11, 7], 1.9487171e-07),
 ('random7', [-1.18, 10], 5.233835553798565),
 ('random8', [-0.18, 3], -0.0058319999999999995),
 ('random9', [0.84, -7], 3.3887926584726418),
 ('random10', [-1.35, 4], 3.321506250000001)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
