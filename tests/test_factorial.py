import sys, os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from math_utils.factorial import factorial

from math_utils.factorial import factorial
import pytest


def test_factorial_zero():
    assert factorial(0) == 1


# def test_factorial_one():
#     assert factorial(1) == 1


# def test_factorial_five():
#     assert factorial(5) == 120


# def test_factorial_six():
#     assert factorial(6) == 720


# def test_factorial_negative():
#     with pytest.raises(ValueError):
#         factorial(-3)
