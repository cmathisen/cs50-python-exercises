from working import convert_time, validate_format, validate_time
import pytest

def test_validate_format():
    validate_format('9:00 AM')
    validate_format('9:00 PM')
    validate_format('9 AM')
    validate_format('9 PM')
    validate_format('1:59 AM')

def test_validate_format_incorrect():
    with pytest.raises(ValueError):
        validate_format('9:00 GM')
        validate_format('9:00 pm')
        validate_format('09 AM')
        validate_format('90 PM')
        validate_format('01:59 AM')

def test_validate_time():
    validate_time('12:00')
    validate_time('9:59')
    validate_time('12')
    validate_time('9')
    validate_time('01:59')

def test_validate_time_incorrect():
    with pytest.raises(ValueError):
        validate_time('90:00')
        validate_time('13:59')
        validate_time('90')
        validate_time('01:61')
