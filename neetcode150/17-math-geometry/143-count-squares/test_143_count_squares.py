"""Autotests for 143. Detect Squares, built from the examples on the NeetCode problem page."""
from nc_support import load_solution, run_design

OPS = ['CountSquares', 'add', 'add', 'add', 'count', 'count', 'add', 'count']
ARGS = [[], [[1, 1]], [[2, 2]], [[1, 2]], [[2, 1]], [[3, 3]], [[2, 2]], [[2, 1]]]
EXPECTED = [None, None, None, None, 1, 0, None, 2]


def test_example1():
    run_design(load_solution(__file__), 'CountSquares', OPS, ARGS, EXPECTED, {})
