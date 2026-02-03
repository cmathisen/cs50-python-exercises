import pytest
from datetime import date
from seasons import convert_date

def test_convert_date():
    assert isinstance(convert_date('1991-12-03'), date)

def test_convert_date_invalid():
    with pytest.raises(ValueError):
        convert_date('1991-18-03')
        convert_date('1991-12-84')
