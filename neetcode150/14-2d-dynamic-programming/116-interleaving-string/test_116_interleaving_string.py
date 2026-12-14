"""Autotests for 116. Interleaving String, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'isInterleave'
SPEC = {}
CASES = [(['aaaa', 'bbbb', 'aabbbbaa'], True), (['', '', ''], True), (['abc', 'xyz', 'abxzcy'], False)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('first-empty', ['', 'abc', 'abc'], True),
 ('second-empty', ['abc', '', 'abc'], True),
 ('wrong-length', ['a', 'b', 'abc'], False),
 ('classic-yes', ['aabcc', 'dbbca', 'aadbbcbcac'], True),
 ('classic-no', ['aabcc', 'dbbca', 'aadbbbaccc'], False),
 ('all-empty-but-s3', ['', '', 'a'], False),
 ('random1', ['bbaa', 'a', 'abbab'], False),
 ('random2', ['', 'bab', 'bab'], True),
 ('random3', ['', 'bbbab', 'bbaba'], False),
 ('random4', ['', 'bbab', 'abbb'], False),
 ('random5', ['bbaa', 'ab', 'abbabb'], False),
 ('random6', ['bbaba', 'aaa', 'bbabaaaa'], True),
 ('random7', ['aa', 'a', 'aaa'], True),
 ('random8', ['aaaba', 'bb', 'bbbabba'], False),
 ('random9', ['', 'a', 'a'], True),
 ('random10', ['bbbbb', 'baba', 'bbbbabbab'], True)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
