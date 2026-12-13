"""Autotests for 006. Encode and Decode Strings, built from the examples on the NeetCode problem page.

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
