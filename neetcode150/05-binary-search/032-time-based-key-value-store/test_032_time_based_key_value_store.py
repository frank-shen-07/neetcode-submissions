"""Autotests for 032. Time Based Key-Value Store, built from the examples on the NeetCode problem page."""
from nc_support import load_solution, run_design

OPS = ['TimeMap', 'set', 'get', 'get', 'set', 'get']
ARGS = [[], ['alice', 'happy', 1], ['alice', 1], ['alice', 2], ['alice', 'sad', 3], ['alice', 3]]
EXPECTED = [None, None, 'happy', 'happy', None, 'sad']


def test_example1():
    run_design(load_solution(__file__), 'TimeMap', OPS, ARGS, EXPECTED, {})
