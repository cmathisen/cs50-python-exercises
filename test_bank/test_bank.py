from bank import value
import pytest

def test_hello():
    assert value('hello') == 0
    assert value('HELLO') == 0
    assert value('hElLo') == 0

def test_h():
    assert value('hooka') == 20
    assert value('Hubba') == 20

def test_no_hello():
    assert value('ello') == 100
    assert value('olleh') == 100
    assert value('') == 100
