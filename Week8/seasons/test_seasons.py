from seasons import convert
import pytest

def test_error():
    with pytest.raises(SystemExit):
        convert("January 1, 1999")
    with pytest.raises(SystemExit):
        convert("2000-24-10")

def test_year_ago():
    assert convert("2021-09-28") == "Two million, seven hundred twenty-five thousand, nine hundred twenty minutes"

def test_future():
    with pytest.raises(SystemExit):
        convert("2029-10-24")


if __name__ == "__main__":
    main()
