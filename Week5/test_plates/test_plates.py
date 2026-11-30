from plates import is_valid

def test_start_zero():
    assert is_valid("AA05") == False

def test_start_with_two_letters():
    assert is_valid("A50") == False

def test_max_six_char():
    assert is_valid("CS5000000") == False

def test_number_between():
    assert is_valid("AA22AA") == False

def test_no_periods():
    assert is_valid("AA.22") == False
