"""Autotests for 097. Alien Dictionary, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Any valid letter order is accepted.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'foreignDictionary'
SPEC = {'special': 'alien'}
CASES = [([['z', 'o']], 'zo'), ([['hrn', 'hrf', 'er', 'enn', 'rfnn']], 'hernf'), ([['abc', 'ab']], '')]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-word', [['abc']], 'abc'),
 ('same-words', [['ab', 'ab']], 'ab'),
 ('cycle', [['a', 'b', 'a']], ''),
 ('prefix-ok', [['ab', 'abc']], 'abc'),
 ('prefix-bad', [['abc', 'ab']], ''),
 ('single-letter', [['z', 'z']], 'z'),
 ('classic', [['wrt', 'wrf', 'er', 'ett', 'rftt']], 'wertf'),
 ('random1', [['a', 'aaad', 'daaa', 'd', 'dadd']], ''),
 ('random2', [['badc', 'daa', 'a', 'a', 'fa']], 'bcdaf'),
 ('random3', [['ffa', 'e', 'ada', 'daa']], 'fead'),
 ('random4', [['e', 'dea', 'edbe', 'dda', 'abdd']], ''),
 ('random5', [['bfb', 'f', 'fd', 'e', 'e', 'eed']], 'bdfe'),
 ('random6', [['f', 'af', 'ddd']], 'fad'),
 ('random7', [['aaba', 'dabd', 'b', 'babd', 'bb', 'bbba']], 'adb'),
 ('random8', [['eee', 'b', 'd']], 'ebd'),
 ('random9', [['eee', 'ecae', 'dff', 'ce', 'cac']], 'efadc'),
 ('random10', [['dbf']], 'dbf')]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
