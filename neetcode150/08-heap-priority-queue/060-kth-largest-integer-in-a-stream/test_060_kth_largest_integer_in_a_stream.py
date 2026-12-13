"""Autotests for 060. Kth Largest Element in a Stream, built from the examples on the NeetCode problem page."""
from nc_support import load_solution, run_design

OPS = ['KthLargest', 'add', 'add', 'add', 'add', 'add']
ARGS = [[3, [1, 2, 3, 3]], [3], [5], [6], [7], [8]]
EXPECTED = [None, 3, 3, 3, 5, 6]


def test_example1():
    run_design(load_solution(__file__), 'KthLargest', OPS, ARGS, EXPECTED, {})
