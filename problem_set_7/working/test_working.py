from working import convert
import pytest

def test_standard_format():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("12:00 PM to 12:00 AM") == "12:00 to 00:00"

def test_edge_cases():
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"
    assert convert("11:59 PM to 11:59 AM") == "23:59 to 11:59"

def test_invalid_inputs():
    with pytest.raises(ValueError):
        convert("9:60 AM to 5:00 PM")  # Invalid minutes
    with pytest.raises(ValueError):
        convert("13:00 AM to 5:00 PM")  # Invalid hour
    with pytest.raises(ValueError):
        convert("9 AM - 5 PM")  # Incorrect separator
    with pytest.raises(ValueError):
        convert("09:00 AM to 17:00 PM")  # Invalid 24-hour format in input
