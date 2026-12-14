"""Autotests for 098. Cheapest Flights Within K Stops, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findCheapestPrice'
SPEC = {}
CASES = [([4, [[0, 1, 200], [1, 2, 100], [1, 3, 300], [2, 3, 100]], 0, 3, 1], 500),
 ([3, [[1, 0, 100], [1, 2, 200], [0, 2, 100]], 1, 2, 1], 200)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('direct-only', [2, [[0, 1, 5]], 0, 1, 0], 5),
 ('no-route', [3, [[0, 1, 5]], 0, 2, 1], -1),
 ('cheaper-needs-more-stops', [4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 100]], 0, 3, 1], 100),
 ('enough-stops', [4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 100]], 0, 3, 2], 3),
 ('classic', [3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0], 500),
 ('random1', [3, [[2, 0, 8], [1, 0, 3], [1, 2, 13]], 0, 1, 2], -1),
 ('random2',
  [6,
   [[2, 0, 10], [0, 3, 13], [5, 4, 19], [4, 0, 8], [1, 0, 11], [3, 0, 18], [0, 5, 20], [2, 3, 1]],
   4,
   5,
   1],
  28),
 ('random3', [2, [[0, 1, 18], [1, 0, 8]], 0, 1, 0], 18),
 ('random4',
  [5,
   [[4, 0, 16],
    [3, 4, 5],
    [0, 1, 13],
    [1, 0, 9],
    [1, 3, 20],
    [2, 4, 17],
    [2, 3, 9],
    [3, 1, 7],
    [2, 1, 7],
    [4, 3, 16],
    [3, 2, 10],
    [0, 3, 3],
    [2, 0, 1],
    [1, 4, 10],
    [3, 0, 7]],
   2,
   1,
   0],
  7),
 ('random5',
  [6,
   [[2, 3, 4],
    [1, 3, 2],
    [4, 0, 16],
    [4, 2, 12],
    [3, 5, 1],
    [3, 4, 4],
    [0, 5, 17],
    [3, 2, 5],
    [3, 1, 19]],
   3,
   5,
   1],
  1),
 ('random6',
  [3, [[2, 0, 7], [0, 2, 6], [1, 0, 14], [0, 1, 10], [2, 1, 18], [1, 2, 13]], 0, 1, 2],
  10),
 ('random7', [3, [[1, 0, 2], [2, 1, 3]], 0, 2, 1], -1),
 ('random8', [3, [[0, 2, 13], [1, 0, 16], [1, 2, 19]], 2, 0, 2], -1),
 ('random9',
  [4,
   [[0, 1, 2],
    [3, 1, 7],
    [2, 3, 13],
    [2, 1, 12],
    [0, 2, 9],
    [1, 2, 12],
    [3, 2, 18],
    [1, 0, 19],
    [0, 3, 15],
    [1, 3, 6]],
   3,
   0,
   1],
  26),
 ('random10', [2, [[1, 0, 6]], 0, 1, 1], -1)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
