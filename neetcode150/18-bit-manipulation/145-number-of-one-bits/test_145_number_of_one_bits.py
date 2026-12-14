"""Autotests for 145. Number of 1 Bits, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'hammingWeight'
SPEC = {}
CASES = [([23], 4), ([2147483645], 30)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('zero', [0], 0),
 ('one', [1], 1),
 ('power-of-two', [1024], 1),
 ('all-ones-31', [2147483647], 31),
 ('all-ones-32', [4294967295], 32),
 ('top-bit', [2147483648], 1),
 ('random1', [3862014290], 15),
 ('random2', [3113548211], 19),
 ('random3', [3077736484], 14),
 ('random4', [2351549216], 12),
 ('random5', [2311017562], 17),
 ('random6', [2472901965], 18),
 ('random7', [3429385111], 15),
 ('random8', [1976738649], 17),
 ('random9', [2931370009], 15),
 ('random10', [321051277], 14)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
