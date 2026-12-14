"""Autotests for 022. Min Stack, built from the examples on the NeetCode problem page."""
from nc_support import load_solution, run_design

OPS = ['MinStack', 'push', 'push', 'push', 'getMin', 'pop', 'top', 'getMin']
ARGS = [[], [1], [2], [0], [], [], [], []]
EXPECTED = [None, None, None, None, 0, None, 2, 1]


def test_example1():
    run_design(load_solution(__file__), 'MinStack', OPS, ARGS, EXPECTED, {})
