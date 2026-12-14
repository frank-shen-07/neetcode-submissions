"""Autotests for 147. Reverse Bits, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'reverseBits'
SPEC = {}
CASES = [([21], 2818572288)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('zero', [0], 0),
 ('one', [1], 2147483648),
 ('top-bit', [2147483648], 1),
 ('all-ones', [4294967295], 4294967295),
 ('classic', [43261596], 964176192),
 ('classic-2', [4294967293], 3221225471),
 ('random1', [3796869485], 3062231623),
 ('random2', [1477801859], 3253643290),
 ('random3', [145326013], 3187578128),
 ('random4', [1761949150], 2074910870),
 ('random5', [145329230], 1915852048),
 ('random6', [2960666765], 2970361357),
 ('random7', [3564829781], 2856279595),
 ('random8', [2942219385], 2653780725),
 ('random9', [3780923645], 3205118599),
 ('random10', [2658486237], 3152195193)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
