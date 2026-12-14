"""Autotests for 142. Multiply Strings, built from the examples on the NeetCode problem page,
plus edge cases and random inputs checked against a reference solution."""
import pytest

from nc_support import load_solution, run_solution

METHOD = 'multiply'
SPEC = {}
CASES = [(['3', '4'], '12'), (['111', '222'], '24642')]


@pytest.mark.parametrize("args, expected", CASES, ids=[f"example{k + 1}" for k in range(len(CASES))])
def test_example(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)


# ---------------------------------------------------------------- more cases
# Edge cases and random inputs (made once with a fixed seed). Every expected
# answer was checked against a reference solution.
EXTRA_CASES = [('zero-left', ['0', '12345'], '0'),
 ('zero-right', ['98', '0'], '0'),
 ('ones', ['1', '1'], '1'),
 ('nines', ['999', '999'], '998001'),
 ('long', ['123456789', '987654321'], '121932631112635269'),
 ('very-long',
  ['999999999999999999999999999999999999999999999999999999999999',
   '999999999999999999999999999999999999999999999999999999999999'],
  '999999999999999999999999999999999999999999999999999999999998000000000000000000000000000000000000000000000000000000000001'),
 ('random1', ['27', '39511'], '1066797'),
 ('random2', ['3582799', '92593626284'], '331744351656688916'),
 ('random3', ['8621', '3899283423'], '33615722389683'),
 ('random4', ['1', '5953330780'], '5953330780'),
 ('random5', ['75613', '8645504'], '653712493952'),
 ('random6', ['1561859', '358633'], '560134178747'),
 ('random7', ['679505623587', '3307'], '2247125097202209'),
 ('random8', ['11', '3143846104'], '34582307144'),
 ('random9', ['860942942', '3522204305'], '3032416936671765310'),
 ('random10', ['58636332', '143327'], '8404169556564')]


@pytest.mark.parametrize("args, expected", [c[1:] for c in EXTRA_CASES], ids=[c[0] for c in EXTRA_CASES])
def test_extra(args, expected):
    run_solution(load_solution(__file__), METHOD, args, expected, SPEC)
