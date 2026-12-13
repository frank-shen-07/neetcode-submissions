"""Autotests for 085. Pacific Atlantic Water Flow, built from the examples on the NeetCode problem page.

Cells may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'pacificAtlantic'
SPEC = {'mode': 'unordered'}
CASES = [([[[4, 2, 7, 3, 4], [7, 4, 6, 4, 7], [6, 3, 5, 3, 6]]],
  [[0, 2], [0, 4], [1, 0], [1, 1], [1, 2], [1, 3], [1, 4], [2, 0]]),
 ([[[1], [1]]], [[0, 0], [1, 0]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
