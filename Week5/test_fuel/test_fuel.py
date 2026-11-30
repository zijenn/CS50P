from fuel import convert, gauge
import pytest

def test_convert():
     with pytest.raises(ZeroDivisionError):
        convert("1/0")
     with pytest.raises(ValueError):
         convert("a/b")
     with pytest.raises(ValueError):
         convert("-1/2")
     assert convert("3/4") == 75

def test_gauge():
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(55) == "55%"