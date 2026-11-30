from twttr import shorten

def test_shorten():
    assert shorten("twitter") == "twttr"
    assert shorten("twItter2,") == "twttr2,"


