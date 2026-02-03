from um import count
import pytest

def test_count():
    assert count('um') == 1
    assert count('um, hello, um, world') == 2
    assert count('UM') == 1
    assert count('um, HELLO, UM, world') == 2

def test_count_beginning_um():
    assert count('umbrella') == 0
    assert count('umbral') == 0
    assert count('UMBRELLA') == 0
    assert count('umBRELLA') == 0

def test_count_ending_um():
    assert count('pendulum') == 0
    assert count('PENDULum') == 0
    assert count('RUM') == 0

def test_count_middle_um():
    assert count('yummy') == 0
    assert count('TUMMY') == 0
