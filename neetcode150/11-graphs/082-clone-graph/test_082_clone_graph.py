"""Autotests for 082. Clone Graph, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Checks the copy's adjacency list, and that no original node is reused.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'cloneGraph'
SPEC = {'args': {'0': 'graph'}, 'ret': 'graph', 'special': 'graph'}
CASES = [([[[2], [1, 3], [2]]], [[2], [1, 3], [2]]), ([[[]]], [[]]), ([[]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('two-nodes', [[[2], [1]]], [[2], [1]]),
 ('triangle', [[[2, 3], [1, 3], [1, 2]]], [[2, 3], [1, 3], [1, 2]]),
 ('square', [[[2, 4], [1, 3], [2, 4], [1, 3]]], [[2, 4], [1, 3], [2, 4], [1, 3]]),
 ('star', [[[2, 3, 4, 5], [1], [1], [1], [1]]], [[2, 3, 4, 5], [1], [1], [1], [1]]),
 ('random1', [[[2], [1]]], [[2], [1]]),
 ('random2',
  [[[2, 4, 5], [1, 3, 6], [2], [1, 6, 7], [1], [2, 4], [4]]],
  [[2, 4, 5], [1, 3, 6], [2], [1, 6, 7], [1], [2, 4], [4]]),
 ('random3', [[[2, 3], [1], [1]]], [[2, 3], [1], [1]]),
 ('random4',
  [[[2, 5, 6], [1, 3, 4], [2, 5, 6], [2], [1, 3], [1, 3]]],
  [[2, 5, 6], [1, 3, 4], [2, 5, 6], [2], [1, 3], [1, 3]]),
 ('random5', [[[2, 3], [1, 3], [1, 2, 4], [3]]], [[2, 3], [1, 3], [1, 2, 4], [3]]),
 ('random6',
  [[[2, 4, 5], [1, 3, 5], [2, 4], [1, 3], [1, 2]]],
  [[2, 4, 5], [1, 3, 5], [2, 4], [1, 3], [1, 2]]),
 ('random7', [[[]]], [[]]),
 ('random8', [[[2, 4], [1, 3], [2, 4], [1, 3]]], [[2, 4], [1, 3], [2, 4], [1, 3]]),
 ('random9', [[[2, 3], [1, 3], [1, 2]]], [[2, 3], [1, 3], [1, 2]]),
 ('random10',
  [[[2], [1, 3, 4, 6, 7], [2, 6], [2, 5, 7], [4, 6], [2, 3, 5, 7], [2, 4, 6]]],
  [[2], [1, 3, 4, 6, 7], [2, 6], [2, 5, 7], [4, 6], [2, 3, 5, 7], [2, 4, 6]])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
