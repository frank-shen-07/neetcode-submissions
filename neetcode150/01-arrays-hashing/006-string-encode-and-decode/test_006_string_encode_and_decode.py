"""Autotests for 006. Encode and Decode Strings, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution.

Checks that decode(encode(strs)) gives strs back.
"""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'encode'
SPEC = {'special': 'codec_roundtrip'}
CASES = [([['Hello', 'World']], ['Hello', 'World']), ([['']], [''])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('empty-list', [[]], []),
 ('several-empty', [['', '', '']], ['', '', '']),
 ('hash-signs', [['#', '##', 'a#b']], ['#', '##', 'a#b']),
 ('digits', [['1', '22', '3#4']], ['1', '22', '3#4']),
 ('digits-and-hash', [['5#hello', '#3', '10#']], ['5#hello', '#3', '10#']),
 ('spaces', [[' ', '  a  ', '']], [' ', '  a  ', '']),
 ('delimiter-like', [[',', ';', '|', ':', '\\n']], [',', ';', '|', ':', '\\n']),
 ('long-string',
  [['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
    'y']],
  ['xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx',
   'y']),
 ('non-ascii', [['héllo', '日本', 'emoji🙂']], ['héllo', '日本', 'emoji🙂']),
 ('random1', [['', '|']], ['', '|']),
 ('random2', [[]], []),
 ('random3', [[';a1 ']], [';a1 ']),
 ('random4', [['#\\', '', 'a:a', 'a:', 'aa::b', '']], ['#\\', '', 'a:a', 'a:', 'aa::b', '']),
 ('random5', [['a|,', ';;,', '', ',\\#|']], ['a|,', ';;,', '', ',\\#|']),
 ('random6', [['\\ ,b', '1\\b ,1']], ['\\ ,b', '1\\b ,1']),
 ('random7', [[';']], [';']),
 ('random8',
  [['ab a |', ';\\;#1a', 'ba|', '|b;', 'a1;']],
  ['ab a |', ';\\;#1a', 'ba|', '|b;', 'a1;']),
 ('random9', [['#a,', '\\1\\', 'b\\|b']], ['#a,', '\\1\\', 'b\\|b']),
 ('random10', [[';|a1: ', '|#::', 'b', 'b#,b', 'aa']], [';|a1: ', '|#::', 'b', 'b#,b', 'aa'])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
