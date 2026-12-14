"""Autotests for 074. Palindrome Partitioning, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Partitions may be in any order.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'partition'
SPEC = {'mode': 'unordered'}
CASES = [(['aab'], [['a', 'a', 'b'], ['aa', 'b']]), (['a'], [['a']])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('all-same',
  ['aaaa'],
  [['a', 'a', 'a', 'a'],
   ['a', 'a', 'aa'],
   ['a', 'aa', 'a'],
   ['a', 'aaa'],
   ['aa', 'a', 'a'],
   ['aa', 'aa'],
   ['aaa', 'a'],
   ['aaaa']]),
 ('no-long-palindromes', ['abc'], [['a', 'b', 'c']]),
 ('whole-palindrome',
  ['racecar'],
  [['r', 'a', 'c', 'e', 'c', 'a', 'r'],
   ['r', 'a', 'cec', 'a', 'r'],
   ['r', 'aceca', 'r'],
   ['racecar']]),
 ('two-same', ['bb'], [['b', 'b'], ['bb']]),
 ('random1',
  ['baaaaba'],
  [['b', 'a', 'a', 'a', 'a', 'b', 'a'],
   ['b', 'a', 'a', 'a', 'aba'],
   ['b', 'a', 'a', 'aa', 'b', 'a'],
   ['b', 'a', 'aa', 'a', 'b', 'a'],
   ['b', 'a', 'aa', 'aba'],
   ['b', 'a', 'aaa', 'b', 'a'],
   ['b', 'aa', 'a', 'a', 'b', 'a'],
   ['b', 'aa', 'a', 'aba'],
   ['b', 'aa', 'aa', 'b', 'a'],
   ['b', 'aaa', 'a', 'b', 'a'],
   ['b', 'aaa', 'aba'],
   ['b', 'aaaa', 'b', 'a'],
   ['baaaab', 'a']]),
 ('random2',
  ['babbabbb'],
  [['b', 'a', 'b', 'b', 'a', 'b', 'b', 'b'],
   ['b', 'a', 'b', 'b', 'a', 'b', 'bb'],
   ['b', 'a', 'b', 'b', 'a', 'bb', 'b'],
   ['b', 'a', 'b', 'b', 'a', 'bbb'],
   ['b', 'a', 'b', 'bab', 'b', 'b'],
   ['b', 'a', 'b', 'bab', 'bb'],
   ['b', 'a', 'bb', 'a', 'b', 'b', 'b'],
   ['b', 'a', 'bb', 'a', 'b', 'bb'],
   ['b', 'a', 'bb', 'a', 'bb', 'b'],
   ['b', 'a', 'bb', 'a', 'bbb'],
   ['b', 'a', 'bbabb', 'b'],
   ['b', 'abba', 'b', 'b', 'b'],
   ['b', 'abba', 'b', 'bb'],
   ['b', 'abba', 'bb', 'b'],
   ['b', 'abba', 'bbb'],
   ['bab', 'b', 'a', 'b', 'b', 'b'],
   ['bab', 'b', 'a', 'b', 'bb'],
   ['bab', 'b', 'a', 'bb', 'b'],
   ['bab', 'b', 'a', 'bbb'],
   ['bab', 'bab', 'b', 'b'],
   ['bab', 'bab', 'bb'],
   ['babbab', 'b', 'b'],
   ['babbab', 'bb']]),
 ('random3',
  ['baabaabb'],
  [['b', 'a', 'a', 'b', 'a', 'a', 'b', 'b'],
   ['b', 'a', 'a', 'b', 'a', 'a', 'bb'],
   ['b', 'a', 'a', 'b', 'aa', 'b', 'b'],
   ['b', 'a', 'a', 'b', 'aa', 'bb'],
   ['b', 'a', 'a', 'baab', 'b'],
   ['b', 'a', 'aba', 'a', 'b', 'b'],
   ['b', 'a', 'aba', 'a', 'bb'],
   ['b', 'aa', 'b', 'a', 'a', 'b', 'b'],
   ['b', 'aa', 'b', 'a', 'a', 'bb'],
   ['b', 'aa', 'b', 'aa', 'b', 'b'],
   ['b', 'aa', 'b', 'aa', 'bb'],
   ['b', 'aa', 'baab', 'b'],
   ['b', 'aabaa', 'b', 'b'],
   ['b', 'aabaa', 'bb'],
   ['baab', 'a', 'a', 'b', 'b'],
   ['baab', 'a', 'a', 'bb'],
   ['baab', 'aa', 'b', 'b'],
   ['baab', 'aa', 'bb'],
   ['baabaab', 'b']]),
 ('random4', ['abab'], [['a', 'b', 'a', 'b'], ['a', 'bab'], ['aba', 'b']]),
 ('random5',
  ['baabba'],
  [['b', 'a', 'a', 'b', 'b', 'a'],
   ['b', 'a', 'a', 'bb', 'a'],
   ['b', 'a', 'abba'],
   ['b', 'aa', 'b', 'b', 'a'],
   ['b', 'aa', 'bb', 'a'],
   ['baab', 'b', 'a']]),
 ('random6', ['ba'], [['b', 'a']]),
 ('random7',
  ['babbabb'],
  [['b', 'a', 'b', 'b', 'a', 'b', 'b'],
   ['b', 'a', 'b', 'b', 'a', 'bb'],
   ['b', 'a', 'b', 'bab', 'b'],
   ['b', 'a', 'bb', 'a', 'b', 'b'],
   ['b', 'a', 'bb', 'a', 'bb'],
   ['b', 'a', 'bbabb'],
   ['b', 'abba', 'b', 'b'],
   ['b', 'abba', 'bb'],
   ['bab', 'b', 'a', 'b', 'b'],
   ['bab', 'b', 'a', 'bb'],
   ['bab', 'bab', 'b'],
   ['babbab', 'b']]),
 ('random8', ['aa'], [['a', 'a'], ['aa']]),
 ('random9', ['bab'], [['b', 'a', 'b'], ['bab']]),
 ('random10',
  ['ababb'],
  [['a', 'b', 'a', 'b', 'b'],
   ['a', 'b', 'a', 'bb'],
   ['a', 'bab', 'b'],
   ['aba', 'b', 'b'],
   ['aba', 'bb']])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
