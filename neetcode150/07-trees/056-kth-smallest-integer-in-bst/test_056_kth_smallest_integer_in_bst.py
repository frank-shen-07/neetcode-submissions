"""Autotests for 056. Kth Smallest Integer in BST, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'kthSmallest'
SPEC = {'args': {'0': 'tree'}}
CASES = [([[2, 1, 3], 1], 1), ([[4, 3, 5, 2, None], 4], 5)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [[1], 1], 1),
 ('left-chain-last', [[4, 3, None, 2, None, 1], 4], 4),
 ('left-chain-first', [[4, 3, None, 2, None, 1], 1], 1),
 ('right-chain', [[1, None, 2, None, 3], 2], 2),
 ('classic', [[5, 3, 6, 2, 4, None, None, 1], 3], 3),
 ('random1', [[11, None, 23], 1], 11),
 ('random2', [[31, 14, 39, 4, 24, 32], 6], 39),
 ('random3', [[6, 2, 37, None, None, 14, None, None, 26, None, 29, None, 30, None, 33], 1], 2),
 ('random4', [[2, 0, 37, None, None, 18, 39, 15], 4], 18),
 ('random5',
  [[11,
    8,
    30,
    6,
    9,
    12,
    39,
    0,
    None,
    None,
    None,
    None,
    13,
    None,
    None,
    None,
    3,
    None,
    20,
    1,
    None,
    None,
    29],
   3],
  3),
 ('random6', [[8, None, 27, 11, 36, None, 14], 3], 14),
 ('random7',
  [[0,
    None,
    11,
    2,
    12,
    None,
    4,
    None,
    24,
    None,
    7,
    16,
    36,
    None,
    None,
    None,
    21,
    34,
    37,
    None,
    22,
    29],
   8],
  21),
 ('random8',
  [[29,
    7,
    33,
    2,
    26,
    30,
    34,
    None,
    None,
    18,
    28,
    None,
    31,
    None,
    None,
    15,
    22,
    None,
    None,
    None,
    None,
    None,
    16],
   12],
  33),
 ('random9', [[21, 1, 23, None, 2, None, 35, None, None, None, 37], 3], 21),
 ('random10', [[4, 0, 9, None, None, 7, 37, None, None, 31, None, 21, None, None, 27], 7], 31)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
