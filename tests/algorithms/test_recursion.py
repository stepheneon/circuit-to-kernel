import pytest
from algorithms import factorial


def test_factorial_base_cases():
    assert factorial(0)==1 and factorial(1)==1


def test_factorial_recursive_case():
    assert factorial(5)==120 and factorial(8)==40320


def test_negative_input_raises():
    with pytest.raises(ValueError): factorial(-1)
