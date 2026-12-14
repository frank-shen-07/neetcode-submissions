"""Autotests for 111. Unique Paths, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'uniquePaths'
SPEC = {}
CASES = [([3, 6], 21), ([3, 3], 6)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('one-by-one', [1, 1], 1),
 ('one-row', [1, 10], 1),
 ('one-column', [10, 1], 1),
 ('two-by-two', [2, 2], 2),
 ('big', [10, 10], 48620),
 ('max-ish', [17, 17], 601080390),
 ('random1', [4, 4], 20),
 ('random2', [6, 11], 3003),
 ('random3', [3, 6], 21),
 ('random4', [8, 2], 8),
 ('random5', [12, 9], 75582),
 ('random6', [3, 2], 3),
 ('random7', [10, 6], 2002),
 ('random8', [11, 11], 184756),
 ('random9', [2, 8], 8),
 ('random10', [3, 11], 66)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
