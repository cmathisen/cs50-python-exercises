from plates import is_valid

def test_invalid_length():
    assert is_valid('') == False
    assert is_valid('1') == False
    assert is_valid('1111111') == False

def test_valid_length():
    assert is_valid('FF') == True
    assert is_valid('FFFFFF') == True

def test_first_characters_not_alpha():
    assert is_valid('1FFFF') == False
    assert is_valid('F1FF') == False

def test_invalid_characters():
    assert is_valid('FFFF?') == False
    assert is_valid('?FF') == False

def test_alpha_after_number():
    assert is_valid('FFF3F') == False

def test_first_number_zero():
    assert is_valid('FF0FF') == False

def test_valid_plates():
    assert is_valid('FFFF') == True
    assert is_valid('FFF111') == True
    assert is_valid('FFF10') == True
    assert is_valid('FSERWE') == True
    assert is_valid('FF1010') == True
