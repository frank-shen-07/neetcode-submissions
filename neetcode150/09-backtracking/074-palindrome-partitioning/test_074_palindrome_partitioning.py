"""Autotests for 074. Palindrome Partitioning, built from the examples on the NeetCode problem page.

Partitions may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'partition'
SPEC = {'mode': 'unordered'}
CASES = [(['aab'], [['a', 'a', 'b'], ['aa', 'b']]), (['a'], [['a']])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
