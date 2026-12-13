"""Autotests for 042. LRU Cache, built from the examples on the NeetCode problem page."""
from nc_support import load_solution, run_design

OPS = ['LRUCache', 'put', 'get', 'put', 'put', 'get', 'get']
ARGS = [[2], [1, 10], [1], [2, 20], [3, 30], [2], [1]]
EXPECTED = [None, None, 10, None, None, 20, -1]


def test_example1():
    run_design(load_solution(__file__), 'LRUCache', OPS, ARGS, EXPECTED, {})
