"""Autotests for 133. Meeting Rooms, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'canAttendMeetings'
SPEC = {'args': {'0': 'intervals'}}
CASES = [([[[0, 30], [5, 10], [15, 20]]], False), ([[[5, 8], [9, 15]]], True)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty', [[]], True),
 ('single', [[[1, 5]]], True),
 ('touching', [[[0, 8], [8, 10]]], True),
 ('same-start', [[[1, 3], [1, 4]]], False),
 ('unsorted-ok', [[[7, 10], [2, 4]]], True),
 ('nested', [[[1, 10], [2, 3]]], False),
 ('random1', [[[8, 14], [6, 29], [4, 18]]], False),
 ('random2', [[[25, 28], [15, 22], [18, 27], [5, 15], [16, 22]]], False),
 ('random3', [[]], True),
 ('random4', [[[0, 3], [5, 15], [15, 23]]], True),
 ('random5', [[[5, 9]]], True),
 ('random6', [[[6, 17], [17, 29], [10, 17]]], False),
 ('random7', [[[5, 13], [0, 28], [9, 28], [1, 23], [8, 11], [6, 9]]], False),
 ('random8', [[[5, 6]]], True),
 ('random9', [[[2, 13], [9, 16], [11, 17], [14, 15]]], False),
 ('random10', [[[13, 26], [20, 24], [17, 18], [19, 28], [14, 27]]], False)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
