from numb3rs import validate
import pytest

def test_validate_not_four_parts():
    assert validate('1.1.1') == False
    assert validate('1.1.1.1.1') == False
    assert validate('11111111') == False

def test_validate_numbers_out_of_range():
    assert validate('1.1.1.256') == False
    assert validate('-1.1.1.1') == False
    assert validate('256.256.256.256') == False

def test_validate_not_int_part():
    assert validate('1.2.3.sdf') == False
    assert validate('a.a.a.a') == False

def test_validate_leading_zeros():
    assert validate('01.001.01.0') == False
    assert validate('100.100.100.01') == False
    assert validate('000.000.000.000') == False

def test_validate():
    assert validate('1.1.1.1') == True
    assert validate('255.255.255.255') == True
    assert validate('0.0.0.0') == True
