"""Autotests for 023. Evaluate Reverse Polish Notation, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'evalRPN'
SPEC = {}
CASES = [([['1', '2', '+', '3', '*', '4', '-']], 5)]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('single-number', [['42']], 42),
 ('negative-number', [['-7']], -7),
 ('truncate-positive', [['7', '2', '/']], 3),
 ('truncate-negative', [['-7', '2', '/']], -3),
 ('truncate-to-zero', [['1', '-3', '/']], 0),
 ('subtraction-order', [['3', '10', '-']], -7),
 ('classic', [['10', '6', '9', '3', '+', '-11', '*', '/', '*', '17', '+', '5', '+']], 22),
 ('multi-digit', [['200', '300', '*']], 60000),
 ('random1', [['8', '9', '7', '/', '*']], 8),
 ('random2',
  [['-2',
    '-8',
    '-',
    '-9',
    '3',
    '/',
    '-',
    '-5',
    '/',
    '5',
    '7',
    '-5',
    '+',
    '/',
    '-3',
    '-8',
    '-',
    '8',
    '5',
    '*',
    '*',
    '*',
    '/']],
  0),
 ('random3', [['4']], 4),
 ('random4', [['-7']], -7),
 ('random5', [['7', '2', '+']], 9),
 ('random6', [['9', '8', '/']], 1),
 ('random7', [['8', '-2', '/']], -4),
 ('random8', [['-9']], -9),
 ('random9', [['5']], 5),
 ('random10', [['-6']], -6)]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
