"""Autotests for 083. Islands and Treasure, built from the examples on the NeetCode problem page.

The grid is checked after your method changes it in place.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'islandsAndTreasure'
SPEC = {'inplace': 0}
CASES = [([[[2147483647, -1, 0, 2147483647],
    [2147483647, 2147483647, 2147483647, -1],
    [2147483647, -1, 2147483647, -1],
    [0, -1, 2147483647, 2147483647]]],
  [[3, -1, 0, 1], [2, 2, 1, -1], [1, -1, 2, -1], [0, -1, 3, 4]]),
 ([[[0, -1], [2147483647, 2147483647]]], [[0, -1], [1, 2]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
