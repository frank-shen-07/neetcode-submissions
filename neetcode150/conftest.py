"""Lets the tests and solutions import nc_support from this folder."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def pytest_configure(config):
    config.addinivalue_line(
        "markers", "large: big inputs that check your solution is fast enough (skip with -m 'not large')")
