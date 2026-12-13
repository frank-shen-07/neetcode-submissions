"""Autotests for 077. Implement Trie (Prefix Tree), built from the examples on the NeetCode problem page."""
from nc_support import load_solution, run_design

OPS = ['PrefixTree', 'insert', 'search', 'search', 'startsWith', 'insert', 'search']
ARGS = [[], ['dog'], ['dog'], ['do'], ['do'], ['do'], ['do']]
EXPECTED = [None, None, True, False, True, None, True]


def test_example1():
    run_design(load_solution(__file__), 'PrefixTree', OPS, ARGS, EXPECTED, {})
