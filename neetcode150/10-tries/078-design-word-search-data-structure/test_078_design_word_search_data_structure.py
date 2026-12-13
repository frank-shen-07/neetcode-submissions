"""Autotests for 078. Design Add and Search Word Data Structure, built from the examples on the NeetCode problem page."""
from nc_support import load_solution, run_design

OPS = ['WordDictionary', 'addWord', 'addWord', 'addWord', 'search', 'search', 'search', 'search']
ARGS = [[], ['day'], ['bay'], ['may'], ['say'], ['day'], ['.ay'], ['b..']]
EXPECTED = [None, None, None, None, False, True, True, True]


def test_example1():
    run_design(load_solution(__file__), 'WordDictionary', OPS, ARGS, EXPECTED, {})
