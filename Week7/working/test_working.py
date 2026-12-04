from working import convert
import pytest

def test_PM():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 PM to 5:00 AM") == "21:00 to 05:00"

def test_invalid():
    with pytest.raises(ValueError):
        convert("24:00 AM to 5 PM")
    with pytest.raises(ValueError):
        convert("9:00 AM 5:00 PM")