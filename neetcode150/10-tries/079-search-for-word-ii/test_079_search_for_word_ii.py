"""Autotests for 079. Word Search II, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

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


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-cell', [[['a']], ['a', 'b']], ['a']),
 ('no-reuse', [[['a', 'b']], ['aba', 'ab', 'ba']], ['ab', 'ba']),
 ('none-found', [[['a', 'b'], ['c', 'd']], ['xyz']], []),
 ('prefix-words',
  [[['o', 'a', 'b', 'n'], ['o', 't', 'a', 'e'], ['a', 'h', 'k', 'r'], ['a', 'f', 'l', 'v']],
   ['oa', 'oaa', 'oath', 'pea', 'eat', 'rain']],
  ['oa', 'oaa', 'oath', 'eat']),
 ('random1', [[['c'], ['a'], ['c'], ['c']], ['cbbc', 'bbca', 'aaa']], []),
 ('random2', [[['a']], ['c', 'cac', 'abc', 'cc', 'aabb']], []),
 ('random3', [[['c', 'b', 'c'], ['c', 'c', 'a']], ['ab', 'bcb', 'abcb', 'b']], ['b']),
 ('random4',
  [[['c', 'b', 'b', 'c'], ['a', 'b', 'c', 'b']], ['a', 'cbb', 'baba', 'b']],
  ['a', 'cbb', 'b']),
 ('random5',
  [[['b', 'c', 'a'], ['c', 'c', 'b']], ['cc', 'a', 'cccb', 'bb', 'c']],
  ['cc', 'a', 'cccb', 'c']),
 ('random6', [[['b'], ['c'], ['b'], ['a']], ['ab', 'b', 'bcb', 'cc']], ['ab', 'b', 'bcb']),
 ('random7', [[['c', 'c'], ['c', 'a'], ['a', 'a'], ['b', 'b']], ['cbbb']], []),
 ('random8', [[['c'], ['c']], ['ca', 'cb', 'aba', 'a', 'aa', 'bbca']], []),
 ('random9', [[['a', 'b', 'b'], ['c', 'b', 'a'], ['c', 'b', 'a'], ['b', 'a', 'c']], ['b']], ['b']),
 ('random10',
  [[['a', 'a'], ['b', 'a'], ['c', 'a']], ['ab', 'bb', 'aa', 'bbcb', 'ac']],
  ['ab', 'aa', 'ac'])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
