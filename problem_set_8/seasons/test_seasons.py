import pytest
from seasons import minutes

def test_default():
    assert minutes("2024-03-09") == "Five hundred twenty-five thousand, six hundred minutes"

def test_invalid_format():
    with pytest.raises(SystemExit) as excinfo:
        minutes("January 1, 1999")
    assert str(excinfo.value) == "Invalid date"

    with pytest.raises(SystemExit) as excinfo:
        minutes("Cat")
    assert str(excinfo.value) == "Invalid date"

def test_invalid_month_or_day():
    with pytest.raises(SystemExit) as excinfo:
        minutes("2024-37-37")
    assert str(excinfo.value) == "Invalid date"
