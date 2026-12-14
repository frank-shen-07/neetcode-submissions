"""Autotests for 128. Partition Labels, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'partitionLabels'
SPEC = {}
CASES = [(['xyxxyzbzbbisl'], [5, 5, 1, 1, 1]), (['abcabc'], [6])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single', ['a'], [1]),
 ('all-same', ['aaaa'], [4]),
 ('all-different', ['abcd'], [1, 1, 1, 1]),
 ('one-part', ['abca'], [4]),
 ('classic', ['ababcbacadefegdehijhklij'], [9, 7, 8]),
 ('random1', ['eb'], [1, 1]),
 ('random2', ['aedacdc'], [7]),
 ('random3', ['ecdbcfaccd'], [1, 9]),
 ('random4', ['eadccaecafefe'], [13]),
 ('random5', ['cbacdcbceddf'], [11, 1]),
 ('random6', ['e'], [1]),
 ('random7', ['becbb'], [5]),
 ('random8', ['baba'], [4]),
 ('random9', ['fcaabaeebced'], [1, 10, 1]),
 ('random10', ['ddbffdfedfa'], [10, 1])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
