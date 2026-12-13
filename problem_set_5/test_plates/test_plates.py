from plates import is_valid

def test_2letters():
    assert is_valid("CS50") == True
    assert is_valid("AB70") == True

def test_charactersLenght():
    assert is_valid("H") == False
    assert is_valid("OUTATIME") == False

def test_punctuation():
    assert is_valid("PI3.14") == False
    assert is_valid("PI3.145") == False
    assert is_valid("CS 50") == False

def test_valid_number_placement():
    assert is_valid("AB123") == True
    assert is_valid("AB12C") == False
    assert is_valid("A123") == False
    assert is_valid("AB012") == False


def test_all_letters():
    assert is_valid("HELLO") == True
    assert is_valid("A") == False
