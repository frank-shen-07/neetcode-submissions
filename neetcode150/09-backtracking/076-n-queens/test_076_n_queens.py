"""Autotests for 076. N-Queens, built from the examples on the NeetCode problem page.

Boards may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'solveNQueens'
SPEC = {'mode': 'unordered'}
CASES = [([4], [['.Q..', '...Q', 'Q...', '..Q.'], ['..Q.', 'Q...', '...Q', '.Q..']]), ([1], [['Q']])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
