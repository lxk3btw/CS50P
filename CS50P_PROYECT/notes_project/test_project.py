from project import remove_all_notes, home, list_data
from unittest.mock import patch


def test_remove_all_notes():
    with open("notes.csv", "w") as f:
        f.write("Title,Note\nTest, Test Note\n")

    remove_all_notes()

    with open("notes.csv") as f:
        assert f.read() == "Title,Note\n"


def test_list_data():
    with open("notes.csv", "w") as f:
        f.write("Title, Note\nTest1,Note1\nTest2,Note2\n")

    data = list_data("notes.csv")
    assert len(data) == 2
    assert data[0]["Title"] == "Test1"


def test_home_after_remove_all():
    remove_all_notes()

    # Mock user input and capture print output
    with patch('builtins.input', return_value='e'):
        result = home()

    assert result == 'e'
