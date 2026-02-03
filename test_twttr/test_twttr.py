from twttr import shorten
import pytest

def test_with_vowels():
    assert shorten('hello') == 'hll'
    assert shorten('clay') == 'cly'

def test_all_vowels():
    assert shorten('aeiou') == ''

def test_no_vowels():
    assert shorten('sky') == 'sky'
    assert shorten('qwrtybnt') == 'qwrtybnt'

def test_empty_string():
    assert shorten('') == ''

def test_all_numbers():
    assert shorten('12345') == '12345'

def test_not_string():
    with pytest.raises(TypeError):
        shorten(1234)
