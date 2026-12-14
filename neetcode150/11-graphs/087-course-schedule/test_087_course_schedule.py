"""Autotests for 087. Course Schedule, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'canFinish'
SPEC = {}
CASES = [([2, [[0, 1]]], True), ([2, [[0, 1], [1, 0]]], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('one-course', [1, []], True),
 ('no-prereqs', [3, []], True),
 ('chain', [4, [[1, 0], [2, 1], [3, 2]]], True),
 ('long-cycle', [4, [[1, 0], [2, 1], [3, 2], [0, 3]]], False),
 ('diamond', [4, [[1, 0], [2, 0], [3, 1], [3, 2]]], True),
 ('cycle-in-part', [5, [[1, 0], [3, 2], [2, 3]]], False),
 ('duplicate-free-two', [2, [[1, 0]]], True),
 ('random1', [2, [[0, 1]]], True),
 ('random2', [5, [[3, 4], [1, 4]]], True),
 ('random3', [4, [[1, 0], [3, 2], [3, 1]]], True),
 ('random4',
  [7, [[0, 1], [6, 2], [1, 2], [4, 3], [6, 4], [2, 3], [0, 2], [4, 5], [6, 0], [6, 3], [4, 1]]],
  True),
 ('random5', [1, []], True),
 ('random6', [6, [[3, 1], [5, 4], [2, 0], [5, 0], [5, 2]]], True),
 ('random7', [5, [[2, 0], [4, 3]]], True),
 ('random8', [2, []], True),
 ('random9', [4, [[3, 1], [0, 2]]], True),
 ('random10', [3, [[0, 1], [0, 2], [1, 2]]], True)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
