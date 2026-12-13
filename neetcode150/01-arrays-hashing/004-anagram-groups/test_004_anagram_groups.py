"""Autotests for 004. Group Anagrams, built from the examples on the NeetCode problem page.

Groups and words may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'groupAnagrams'
SPEC = {'mode': 'unordered_deep'}
CASES = [([['act', 'pots', 'tops', 'cat', 'stop', 'hat']],
  [['hat'], ['act', 'cat'], ['stop', 'pots', 'tops']]),
 ([['x']], [['x']]),
 ([['']], [['']])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
