"""Autotests for 066. Find Median From Data Stream, built from the examples on the NeetCode problem page."""
from nc_support import load_solution, run_design

OPS = ['MedianFinder', 'addNum', 'findMedian', 'addNum', 'findMedian', 'addNum', 'findMedian']
ARGS = [[], [1], [], [3], [], [2], []]
EXPECTED = [None, None, 1.0, None, 2.0, None, 2.0]


def test_example1():
    run_design(load_solution(__file__), 'MedianFinder', OPS, ARGS, EXPECTED, {})
