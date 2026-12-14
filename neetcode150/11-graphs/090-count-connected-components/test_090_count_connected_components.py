"""Autotests for 090. Number of Connected Components in an Undirected Graph, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'countComponents'
SPEC = {}
CASES = [([5, [[0, 1], [1, 2], [3, 4]]], 2), ([5, [[0, 1], [1, 2], [2, 3], [3, 4]]], 1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-node', [1, []], 1),
 ('no-edges', [4, []], 4),
 ('all-connected', [3, [[0, 1], [1, 2]]], 1),
 ('cycle', [3, [[0, 1], [1, 2], [2, 0]]], 1),
 ('pairs', [6, [[0, 1], [2, 3], [4, 5]]], 3),
 ('random1', [8, [[2, 0], [0, 1], [3, 0], [2, 4], [6, 4], [7, 3], [4, 3], [7, 5], [2, 5]]], 1),
 ('random2', [6, [[5, 3], [2, 4], [0, 1], [5, 4], [3, 1], [2, 0]]], 1),
 ('random3', [8, [[7, 0], [6, 2], [0, 1], [2, 4], [2, 1], [5, 7]]], 2),
 ('random4', [7, [[4, 1], [6, 2], [5, 4], [2, 0], [4, 6], [1, 3], [1, 0]]], 1),
 ('random5', [4, [[1, 0], [0, 3]]], 2),
 ('random6', [5, [[2, 0], [3, 4], [0, 1]]], 2),
 ('random7', [1, []], 1),
 ('random8', [7, [[0, 4], [0, 1], [1, 2], [2, 3], [2, 5], [6, 5]]], 1),
 ('random9', [5, [[2, 4], [1, 2], [3, 1], [4, 3], [1, 0], [0, 4]]], 1),
 ('random10', [3, [[1, 0]]], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
