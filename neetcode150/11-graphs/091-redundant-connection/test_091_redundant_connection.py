"""Autotests for 091. Redundant Connection, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findRedundantConnection'
SPEC = {}
CASES = [([[[1, 2], [1, 3], [3, 4], [2, 4]]], [2, 4]), ([[[1, 2], [1, 3], [1, 4], [3, 4], [4, 5]]], [3, 4])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('triangle', [[[1, 2], [2, 3], [1, 3]]], [1, 3]),
 ('cycle-at-start', [[[1, 2], [2, 3], [3, 1], [3, 4]]], [3, 1]),
 ('long-cycle', [[[1, 2], [2, 3], [3, 4], [4, 5], [5, 1]]], [5, 1]),
 ('classic', [[[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]], [1, 4]),
 ('random1', [[[1, 5], [2, 3], [1, 2], [2, 5], [3, 4]]], [2, 5]),
 ('random2', [[[1, 3], [3, 5], [6, 8], [5, 6], [6, 9], [1, 7], [5, 8], [1, 2], [1, 4]]], [5, 8]),
 ('random3', [[[1, 3], [3, 7], [1, 4], [2, 5], [4, 8], [3, 4], [2, 9], [3, 6], [1, 2]]], [3, 4]),
 ('random4', [[[1, 2], [1, 3], [2, 3]]], [2, 3]),
 ('random5', [[[5, 6], [4, 7], [1, 5], [1, 3], [1, 2], [3, 4], [1, 6]]], [1, 6]),
 ('random6', [[[1, 2], [4, 8], [1, 5], [2, 6], [4, 6], [3, 7], [1, 4], [1, 3]]], [1, 4]),
 ('random7', [[[3, 4], [1, 2], [2, 3], [1, 6], [2, 4], [4, 5]]], [2, 4]),
 ('random8', [[[1, 3], [2, 3], [1, 2]]], [1, 2]),
 ('random9', [[[1, 4], [1, 2], [5, 9], [5, 6], [1, 5], [1, 8], [5, 7], [2, 3], [4, 5]]], [4, 5]),
 ('random10', [[[2, 3], [2, 4], [1, 2], [1, 5], [4, 6], [1, 4]]], [1, 4])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
