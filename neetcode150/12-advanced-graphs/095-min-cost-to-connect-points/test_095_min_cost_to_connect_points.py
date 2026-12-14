"""Autotests for 095. Min Cost to Connect Points, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'minCostConnectPoints'
SPEC = {}
CASES = [([[[0, 0], [2, 2], [3, 3], [2, 4], [4, 2]]], 10)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[[0, 0]]], 0),
 ('two', [[[0, 0], [3, 4]]], 7),
 ('line', [[[0, 0], [0, 1], [0, 2], [0, 3]]], 3),
 ('negatives', [[[-1000000, -1000000], [1000000, 1000000]]], 4000000),
 ('classic', [[[3, 12], [-2, 5], [-4, 1]]], 18),
 ('random1', [[[-5, 6], [-4, -7], [-3, 9], [3, 8]]], 26),
 ('random2', [[[0, -3], [10, 9], [9, 9], [5, -6], [9, -4], [-4, -7], [4, -2]]], 38),
 ('random3', [[[1, 0], [5, 5], [-2, -3], [3, 10]]], 22),
 ('random4', [[[9, -7], [2, 9], [8, -8], [7, -2]]], 25),
 ('random5', [[[-6, 5], [2, 7], [6, -5], [0, -10], [7, 2], [9, -2], [-6, 3], [-10, 4]]], 50),
 ('random6', [[[7, 9], [6, -8], [-4, 7]]], 31),
 ('random7', [[[8, 8], [7, -8], [-8, -4], [-5, 6], [-7, 9], [5, 3], [10, -4], [-7, -8]]], 63),
 ('random8', [[[9, -10], [-1, -3], [-4, 7], [-8, 3]]], 38),
 ('random9', [[[-9, -8], [-2, 2], [-9, -5], [0, 5]]], 22),
 ('random10', [[[4, 4], [2, -2], [5, 8], [-4, -7], [4, 5], [0, -8], [-3, 5]]], 33)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
