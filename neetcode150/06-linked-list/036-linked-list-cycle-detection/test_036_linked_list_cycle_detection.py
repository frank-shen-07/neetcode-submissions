"""Autotests for 036. Linked List Cycle Detection, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'hasCycle'
SPEC = {'args': {'0': 'linked'}, 'special': 'cycle'}
CASES = [([[1, 2, 3, 4], 1], True), ([[1, 2], -1], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty', [[], -1], False),
 ('single-no-cycle', [[1], -1], False),
 ('single-self-loop', [[1], 0], True),
 ('two-loop-to-head', [[1, 2], 0], True),
 ('loop-to-tail', [[1, 2, 3, 4], 3], True),
 ('long-no-cycle',
  [[0,
    1,
    2,
    3,
    4,
    5,
    6,
    7,
    8,
    9,
    10,
    11,
    12,
    13,
    14,
    15,
    16,
    17,
    18,
    19,
    20,
    21,
    22,
    23,
    24,
    25,
    26,
    27,
    28,
    29,
    30,
    31,
    32,
    33,
    34,
    35,
    36,
    37,
    38,
    39,
    40,
    41,
    42,
    43,
    44,
    45,
    46,
    47,
    48,
    49],
   -1],
  False),
 ('random1', [[5, -4, -4, -5, -4, 0], 2], True),
 ('random2', [[-5, 0], 0], True),
 ('random3', [[-4, 4, 3, -1, 2, -1, -3, 5, 4], 1], True),
 ('random4', [[], -1], False),
 ('random5', [[-3], 0], True),
 ('random6', [[-2, -1, 0, -3, 0], -1], False),
 ('random7', [[-1], -1], False),
 ('random8', [[0, 0, 3, 3], 0], True),
 ('random9', [[-4, -3, 0, 0, 3, 4, -5], 2], True),
 ('random10', [[-1, -3, 0, -5, -5, -2, 5, -3, -1, 3], 6], True)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
