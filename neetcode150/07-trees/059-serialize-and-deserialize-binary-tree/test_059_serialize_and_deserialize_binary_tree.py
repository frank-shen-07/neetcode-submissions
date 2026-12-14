"""Autotests for 059. Serialize and Deserialize Binary Tree, built from the examples on the NeetCode problem page."""
import pytest

from nc_support import load_solution, run_tree_codec

CASES = [[1, 2, 3, None, None, 4, 5], []]


@pytest.mark.parametrize("vals", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(vals):
    run_tree_codec(load_solution(__file__), vals)
