"""Autotests for 150. Reverse Integer, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'reverse'
SPEC = {}
CASES = [([1234], 4321), ([-1234], -4321), ([1234236467], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('zero', [0], 0),
 ('trailing-zeros', [1200], 21),
 ('negative-trailing-zeros', [-1200], -21),
 ('single-digit', [7], 7),
 ('max-int', [2147483647], 0),
 ('min-int', [-2147483648], 0),
 ('just-fits', [1463847412], 2147483641),
 ('just-overflows', [1563847412], 0),
 ('negative-just-fits', [-1463847412], -2147483641),
 ('negative-overflow', [-1563847412], 0),
 ('random1', [-1555908257], 0),
 ('random2', [149848174], 471848941),
 ('random3', [-1119867171], -1717689111),
 ('random4', [-2088701221], -1221078802),
 ('random5', [-91548076], -67084519),
 ('random6', [-1063357831], -1387533601),
 ('random7', [-931151459], -954151139),
 ('random8', [-542709434], -434907245),
 ('random9', [650110618], 816011056),
 ('random10', [1737941822], 0)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
