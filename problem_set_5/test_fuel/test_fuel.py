import pytest
from fuel import convert, gauge

def test_percentages():
    assert convert("3/4") == 75
    assert convert("1/2") == 50
    assert convert("1/4") == 25

def test_letters():
    assert gauge(1) == "E"
    assert gauge(0) == "E"
    assert gauge(100) == "F"
    assert gauge(99) == "F"
    assert gauge(75) == "75%"

def test_dog():
    with pytest.raises(ValueError):
        convert("dog")
