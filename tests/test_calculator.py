import math
import pytest
from calculator.calculator import *

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 3) == 2

def test_multiply():
    assert multiply(2, 4) == 8

def test_divide():
    assert divide(10, 2) == 5

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)

def test_square():
    assert square(4) == 16

def test_square_root():
    assert square_root(9) == 3

def test_square_root_negative():
    with pytest.raises(ValueError):
        square_root(-1)

def test_log():
    assert round(log(math.e), 2) == 1.00

def test_log_invalid():
    with pytest.raises(ValueError):
        log(0)

def test_sin():
    assert round(sin(0), 2) == 0.00

def test_cos():
    assert round(cos(0), 2) == 1.00

def test_percentage():
    assert percentage(50, 200) == 25

def test_percentage_divide_by_zero():
    with pytest.raises(ValueError):
        percentage(50, 0)