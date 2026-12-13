"""Autotests for 070. Permutations, built from the examples on the NeetCode problem page.

Permutations may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'permute'
SPEC = {'mode': 'unordered'}
CASES = [([[1, 2, 3]], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]), ([[7]], [[7]])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
