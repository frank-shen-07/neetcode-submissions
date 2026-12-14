"""Autotests for 088. Course Schedule II, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Any valid course order is accepted.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findOrder'
SPEC = {'special': 'course_order'}
CASES = [([3, [[1, 0]]], [0, 1, 2]), ([3, [[0, 1], [1, 2], [2, 0]]], [])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('one-course', [1, []], [0]),
 ('no-prereqs', [3, []], [2, 1, 0]),
 ('chain', [4, [[1, 0], [2, 1], [3, 2]]], [0, 1, 2, 3]),
 ('diamond', [4, [[1, 0], [2, 0], [3, 1], [3, 2]]], [0, 2, 1, 3]),
 ('cycle', [2, [[0, 1], [1, 0]]], []),
 ('cycle-in-part', [5, [[1, 0], [3, 2], [2, 3]]], []),
 ('random1', [5, [[4, 2]]], [3, 2, 4, 1, 0]),
 ('random2', [1, []], [0]),
 ('random3', [2, []], [1, 0]),
 ('random4', [3, [[1, 0]]], [2, 0, 1]),
 ('random5', [7, [[2, 3], [6, 0]]], [5, 4, 3, 2, 1, 0, 6]),
 ('random6', [6, [[1, 0], [5, 4], [4, 2], [5, 2]]], [3, 2, 4, 5, 0, 1]),
 ('random7',
  [7, [[0, 4], [0, 3], [0, 6], [3, 0], [6, 3], [5, 0], [2, 6], [5, 6], [1, 6], [2, 5]]],
  []),
 ('random8', [7, [[5, 3], [5, 4], [1, 4], [4, 3]]], [6, 3, 4, 1, 5, 2, 0]),
 ('random9', [6, [[1, 5], [2, 3], [4, 5], [0, 5], [5, 3], [2, 5]]], [3, 5, 2, 0, 4, 1]),
 ('random10', [6, [[2, 4], [4, 0], [5, 3], [2, 3], [1, 0], [4, 1], [5, 2]]], [3, 0, 1, 4, 2, 5])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
