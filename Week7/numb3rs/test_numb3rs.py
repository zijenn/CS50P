from numb3rs import validate

def test_larger_than_255():
    assert validate("10.300.10.10") == False

def test_more_than_four_numbers():
    assert validate("10.10.10.10.10") == False
