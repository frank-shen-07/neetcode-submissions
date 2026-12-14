"""Autotests for 092. Word Ladder, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'ladderLength'
SPEC = {}
CASES = [(['cat', 'sag', ['bat', 'bag', 'sag', 'dag', 'dot']], 4),
 (['cat', 'sag', ['bat', 'bag', 'sat', 'dag', 'dot']], 0)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('one-step', ['hot', 'dot', ['dot']], 2),
 ('end-missing', ['hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log']], 0),
 ('classic', ['hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']], 5),
 ('begin-in-list', ['a', 'c', ['a', 'b', 'c']], 2),
 ('no-path', ['aaa', 'bbb', ['bbb', 'ccc']], 0),
 ('random1',
  ['ccc', 'abb', ['caa', 'cca', 'bab', 'bca', 'ccb', 'cbb', 'abb', 'aca', 'baa', 'aab']],
  4),
 ('random2', ['bcc', 'zzz', ['bbc', 'bcc', 'ccc', 'cbc', 'cab', 'aab']], 0),
 ('random3',
  ['bbc', 'bcc', ['abc', 'bba', 'bbc', 'bcc', 'cbc', 'cac', 'cab', 'abb', 'aca', 'bbb', 'bca']],
  2),
 ('random4', ['bbc', 'abb', ['abb', 'aca']], 0),
 ('random5', ['bbc', 'aba', ['cca', 'bbc', 'aba', 'bcc', 'ccc', 'cac', 'cab', 'bcb', 'acb']], 0),
 ('random6', ['bcc', 'aab', ['bab', 'ccc', 'cbc', 'cba', 'aab']], 0),
 ('random7', ['cbb', 'cac', ['acc', 'bbc', 'cac', 'abb', 'bcb', 'acb']], 0),
 ('random8', ['abc', 'caa', ['ccb', 'caa', 'aaa', 'bac']], 0),
 ('random9',
  ['baa',
   'aca',
   ['aab', 'bbc', 'aba', 'ccc', 'cbc', 'ccb', 'abb', 'aca', 'bcb', 'bbb', 'acb', 'bca']],
  3),
 ('random10', ['ccc', 'ccb', ['abc', 'bba', 'aba', 'bcc', 'ccc', 'ccb', 'cbb', 'abb', 'aab']], 2)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
