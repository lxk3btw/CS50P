import pytest

from bank import value


def test_hello():
    assert value("hello") == 0
    assert value ("Hello David") == 0

def test_startsWithH():
    assert value("Hi") == 20
    assert value("hi") == 20
    assert value("Hi David") == 20

def test_anythingElse():
    assert value("What's Up") == 100
    assert value("Welcome") == 100
    assert value("Good to see you") == 100

def test_str():
    with pytest.raises(AttributeError):
        value(2)
