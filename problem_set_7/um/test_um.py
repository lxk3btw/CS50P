from um import count

def test_default():
    assert count("Hi, my name is Luke") == 0
    assert count("hello, um, world") == 1
    assert count("um, hello, um, world") == 2
    assert count("idk, um") == 1


def test_word_contains_um():
    assert count("yummy") == 0
    assert count("Apium") == 0
    assert count("Numerical") == 0
    assert count("um...") == 1


def test_case_insensitively():
    assert count("Hello, UM, world") == 1
    assert count("Um, hello, uM, world") == 2
