"""Autotests for 004. Group Anagrams, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Groups and words may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'groupAnagrams'
SPEC = {'mode': 'unordered_deep'}
CASES = [([['act', 'pots', 'tops', 'cat', 'stop', 'hat']],
  [['hat'], ['act', 'cat'], ['stop', 'pots', 'tops']]),
 ([['x']], [['x']]),
 ([['']], [['']])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('all-same-group', [['abc', 'bca', 'cab']], [['abc', 'bca', 'cab']]),
 ('all-different', [['a', 'b', 'c']], [['a'], ['b'], ['c']]),
 ('duplicates', [['ab', 'ab', 'ba']], [['ab', 'ab', 'ba']]),
 ('empty-strings', [['', '', 'a']], [['', ''], ['a']]),
 ('same-letters-diff-counts', [['aab', 'abb', 'bab']], [['aab'], ['abb', 'bab']]),
 ('single-letters', [['z', 'z']], [['z', 'z']]),
 ('one-word', [['listen']], [['listen']]),
 ('long-words',
  [['abcdefghij', 'jihgfedcba', 'abcdefghii']],
  [['abcdefghij', 'jihgfedcba'], ['abcdefghii']]),
 ('random1', [['ca', 'cccc', 'a']], [['ca'], ['cccc'], ['a']]),
 ('random2', [['ac', 'ca', '', 'bca']], [['ac', 'ca'], [''], ['bca']]),
 ('random3',
  [['a', 'a', 'c', 'c', 'c', 'a', 'aba', 'aab']],
  [['a', 'a', 'a'], ['c', 'c', 'c'], ['aba', 'aab']]),
 ('random4', [['bcb', 'cbb']], [['bcb', 'cbb']]),
 ('random5', [['ac', 'b', 'ac', '', '']], [['ac', 'ac'], ['b'], ['', '']]),
 ('random6', [['cac', '', '', 'cac']], [['cac', 'cac'], ['', '']]),
 ('random7', [['ca']], [['ca']]),
 ('random8',
  [['a', 'a', '', 'caa', 'aac', 'aac', 'a', 'aac', 'a']],
  [['a', 'a', 'a', 'a'], [''], ['caa', 'aac', 'aac', 'aac']]),
 ('random9', [['abba', '', 'abab']], [['abba', 'abab'], ['']]),
 ('random10', [['caa', 'aca', 'c', 'ca']], [['caa', 'aca'], ['c'], ['ca']])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
