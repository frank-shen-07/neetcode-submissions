"""Autotests for 079. Word Search II, built from the examples on the NeetCode problem page.

Words may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findWords'
SPEC = {'mode': 'unordered'}
CASES = [([[['a', 'b', 'c', 'd'], ['s', 'a', 'a', 't'], ['a', 'c', 'k', 'e'], ['a', 'c', 'd', 'n']],
   ['bat', 'cat', 'back', 'backend', 'stack']],
  ['cat', 'back', 'backend']),
 ([[['x', 'o'], ['x', 'o']], ['xoxo']], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
