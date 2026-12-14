"""Autotests for 093. Network Delay Time, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'networkDelayTime'
SPEC = {}
CASES = [([[[1, 2, 1], [2, 3, 1], [1, 4, 4], [3, 4, 1]], 4, 1], 3), ([[[1, 2, 1], [2, 3, 1]], 3, 2], -1)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-node', [[], 1, 1], 0),
 ('one-edge-wrong-way', [[[2, 1, 1]], 2, 1], -1),
 ('zero-weights', [[[1, 2, 0], [2, 3, 0]], 3, 1], 0),
 ('shorter-indirect', [[[1, 2, 10], [1, 3, 1], [3, 2, 1]], 3, 1], 2),
 ('classic', [[[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2], 2),
 ('random1', [[[3, 1, 10], [2, 3, 0], [2, 1, 7], [1, 2, 9], [1, 3, 8]], 3, 3], 19),
 ('random2', [[[1, 2, 7], [2, 1, 5]], 2, 1], 7),
 ('random3',
  [[[1, 6, 10],
    [5, 2, 5],
    [2, 5, 10],
    [2, 3, 2],
    [3, 1, 9],
    [2, 4, 5],
    [6, 1, 5],
    [4, 3, 5],
    [6, 3, 8],
    [5, 3, 10],
    [4, 6, 9],
    [4, 2, 8],
    [6, 4, 4],
    [1, 3, 10],
    [3, 5, 0],
    [1, 2, 5],
    [3, 2, 4],
    [1, 4, 8]],
   6,
   6],
  10),
 ('random4', [[[4, 1, 2]], 5, 1], -1),
 ('random5', [[], 1, 1], 0),
 ('random6',
  [[[2, 3, 4],
    [4, 3, 4],
    [3, 1, 7],
    [2, 6, 5],
    [1, 2, 3],
    [5, 3, 10],
    [1, 6, 7],
    [5, 4, 2],
    [5, 1, 6],
    [4, 5, 3],
    [2, 4, 2],
    [6, 2, 3],
    [1, 3, 4],
    [6, 4, 2],
    [1, 5, 1],
    [3, 4, 9],
    [6, 1, 3],
    [6, 5, 7],
    [3, 2, 8],
    [5, 6, 9],
    [2, 1, 6],
    [4, 2, 7],
    [3, 6, 2],
    [4, 1, 9],
    [1, 4, 1],
    [2, 5, 2],
    [5, 2, 0],
    [4, 6, 4]],
   6,
   1],
  5),
 ('random7', [[[3, 6, 8], [1, 4, 6]], 6, 3], -1),
 ('random8', [[], 2, 2], -1),
 ('random9', [[[1, 4, 9], [1, 3, 8], [4, 1, 2], [3, 4, 9]], 4, 1], -1),
 ('random10', [[[2, 1, 0], [1, 3, 2], [3, 2, 0]], 3, 1], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
