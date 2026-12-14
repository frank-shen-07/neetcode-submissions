"""Autotests for 059. Serialize and Deserialize Binary Tree, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_tree_codec

CASES = [[1, 2, 3, None, None, 4, 5], []]


@pytest.mark.parametrize("vals", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(vals):
    run_tree_codec(load_solution(__file__), vals)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', [1]),
 ('negative', [-5]),
 ('left-chain', [1, 2, None, 3, None, 4, None, 5]),
 ('right-chain', [1, None, 2, None, 3, None, 4, None, 5]),
 ('multi-digit', [1000, -1000, 999]),
 ('zeros', [0, 0, 0, None, 0]),
 ('random1', [-777]),
 ('random2', [-510, None, 184, 868]),
 ('random3', [91]),
 ('random4', []),
 ('random5', [-501, -221, -602, 518, -192, None, None, None, -457]),
 ('random6', [373, None, -636, 638, 988, 105]),
 ('random7', [835, -485, -341, -996, -397, -129, None, None, None, -950, None, -870]),
 ('random8',
  [-409,
   684,
   857,
   None,
   None,
   -929,
   59,
   -356,
   None,
   None,
   990,
   None,
   None,
   -578,
   -108,
   -241,
   117,
   None,
   218,
   None,
   None,
   737]),
 ('random9', [-992, 522, 698, -591, -533, -993]),
 ('random10',
  [635,
   546,
   353,
   -516,
   701,
   370,
   None,
   834,
   None,
   -838,
   530,
   None,
   190,
   None,
   None,
   None,
   633,
   None,
   -734,
   None,
   None,
   None,
   666])]


@pytest.mark.parametrize("vals", [c[1] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(vals):
    run_tree_codec(load_solution(__file__), vals)
