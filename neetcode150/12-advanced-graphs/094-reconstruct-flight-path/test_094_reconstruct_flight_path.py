"""Autotests for 094. Reconstruct Flight Path, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'findItinerary'
SPEC = {}
CASES = [([[['BUF', 'HOU'], ['HOU', 'SEA'], ['JFK', 'BUF']]], ['JFK', 'BUF', 'HOU', 'SEA']),
 ([[['HOU', 'JFK'], ['SEA', 'JFK'], ['JFK', 'SEA'], ['JFK', 'HOU']]],
  ['JFK', 'HOU', 'JFK', 'SEA', 'JFK'])]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('one-ticket', [[['JFK', 'ATL']]], ['JFK', 'ATL']),
 ('round-trip', [[['JFK', 'ATL'], ['ATL', 'JFK']]], ['JFK', 'ATL', 'JFK']),
 ('dead-end-first',
  [[['JFK', 'KUL'], ['JFK', 'NRT'], ['NRT', 'JFK']]],
  ['JFK', 'NRT', 'JFK', 'KUL']),
 ('classic',
  [[['JFK', 'SFO'], ['JFK', 'ATL'], ['SFO', 'ATL'], ['ATL', 'JFK'], ['ATL', 'SFO']]],
  ['JFK', 'ATL', 'JFK', 'SFO', 'ATL', 'SFO']),
 ('duplicate-tickets',
  [[['JFK', 'ATL'], ['ATL', 'JFK'], ['JFK', 'ATL'], ['ATL', 'JFK']]],
  ['JFK', 'ATL', 'JFK', 'ATL', 'JFK']),
 ('random1',
  [[['JFK', 'SFO'],
    ['ATL', 'SFO'],
    ['JFK', 'ATL'],
    ['SFO', 'ATL'],
    ['ATL', 'LAX'],
    ['SFO', 'ATL'],
    ['ATL', 'JFK'],
    ['LAX', 'ATL']]],
  ['JFK', 'ATL', 'JFK', 'SFO', 'ATL', 'LAX', 'ATL', 'SFO', 'ATL']),
 ('random2', [[['SFO', 'JFK'], ['JFK', 'SFO']]], ['JFK', 'SFO', 'JFK']),
 ('random3', [[['JFK', 'ATL']]], ['JFK', 'ATL']),
 ('random4',
  [[['JFK', 'ATL'], ['JFK', 'ATL'], ['ATL', 'JFK'], ['ATL', 'JFK'], ['JFK', 'ATL']]],
  ['JFK', 'ATL', 'JFK', 'ATL', 'JFK', 'ATL']),
 ('random5',
  [[['ATL', 'SFO'],
    ['SFO', 'JFK'],
    ['SFO', 'ATL'],
    ['SFO', 'ATL'],
    ['JFK', 'SFO'],
    ['ATL', 'SFO'],
    ['JFK', 'SFO']]],
  ['JFK', 'SFO', 'ATL', 'SFO', 'ATL', 'SFO', 'JFK', 'SFO']),
 ('random6', [[['JFK', 'ATL'], ['ATL', 'JFK'], ['JFK', 'ATL']]], ['JFK', 'ATL', 'JFK', 'ATL']),
 ('random7',
  [[['SFO', 'LAX'],
    ['SFO', 'ATL'],
    ['ATL', 'LAX'],
    ['JFK', 'SFO'],
    ['LAX', 'SFO'],
    ['LAX', 'ATL']]],
  ['JFK', 'SFO', 'ATL', 'LAX', 'SFO', 'LAX', 'ATL']),
 ('random8', [[['LAX', 'JFK'], ['JFK', 'LAX']]], ['JFK', 'LAX', 'JFK']),
 ('random9', [[['ATL', 'SFO'], ['LAX', 'ATL'], ['JFK', 'LAX']]], ['JFK', 'LAX', 'ATL', 'SFO']),
 ('random10',
  [[['SFO', 'JFK'],
    ['JFK', 'ATL'],
    ['JFK', 'SFO'],
    ['ATL', 'JFK'],
    ['JFK', 'ATL'],
    ['ATL', 'JFK'],
    ['JFK', 'ATL']]],
  ['JFK', 'ATL', 'JFK', 'ATL', 'JFK', 'SFO', 'JFK', 'ATL'])]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
