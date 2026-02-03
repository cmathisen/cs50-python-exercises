from fuel import convert, gauge
import pytest

def test_convert_not_integers():
    with pytest.raises(ValueError):
        convert('cat/dog')
    with pytest.raises(ValueError):
        convert('1/dog')
    with pytest.raises(ValueError):
        convert('dog/222')

def test_convert_invalid_fraction():
    with pytest.raises(ValueError):
        convert('60/4')
    with pytest.raises(ValueError):
        convert('-1/20')
    with pytest.raises(ValueError):
        convert('4/-4')

def test_convert_zero_division():
    with pytest.raises(ZeroDivisionError):
        convert('0/0')

def test_convert():
    assert convert('1/2') == 50
    assert convert('1/3') == 33
    assert convert('1/1') == 100
    assert convert('5/5') == 100
    assert convert('0/100') == 0

def test_gauge_empty():
    empty_values = [0, 0.01, .5, .7555523423423, 1]
    for value in empty_values:
        assert gauge(value) == 'E'

def test_gauge_full():
    full_values = [99, 99.00001, 99.23423423, 100.0000000]
    for value in full_values:
        assert gauge(value) == 'F'

def test_gauge():
    values = [2, 45, 89, 98]
    for value in values:
        assert gauge(value) == f"{value}%"
