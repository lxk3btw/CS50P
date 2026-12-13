from numb3rs import validate

def test_range():
    assert validate("1.2.3.4") == True
    assert validate("127.0.0.1") == True
    assert validate("255.255.255.0") == True
    assert validate("275.3.6.28") == False
    assert validate("1.3.300.28") == False

def test_definitely_not_an_ip():
    assert validate("cat") == False
    assert validate("dog") == False
    assert validate("David Malan") == False

def test_number_of_characters_or_dots():
    assert validate("0.0.0.0.0") == False
    assert validate("275.3.6.28.0") == False
    assert validate("1.2.3") == False
    assert validate("1.2.3.") == False
