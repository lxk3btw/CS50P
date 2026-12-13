from twttr import shorten

def test_words():
    assert shorten("twitter") == "twttr"
    assert shorten("Dragonite") == "Drgnt"

def test_capitalize():
    assert shorten("HELLO WORLD") == "HLL WRLD"

def test_numbers():
    assert shorten("cas50") == "cs50"

def test_punctuation():
    assert shorten("hello,") == "hll,"
