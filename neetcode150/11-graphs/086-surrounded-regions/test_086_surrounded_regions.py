"""Autotests for 086. Surrounded Regions, built from the examples on the NeetCode problem page.

The board is checked after your method changes it in place.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'solve'
SPEC = {'inplace': 0}
CASES = [([[['X', 'X', 'X', 'X'], ['X', 'O', 'O', 'X'], ['X', 'X', 'O', 'X'], ['X', 'O', 'X', 'X']]],
  [['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'X', 'X', 'X'], ['X', 'O', 'X', 'X']]),
 ([[['X']]], [['X']])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
