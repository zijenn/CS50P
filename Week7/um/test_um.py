from um import count


def test_normal_word():
    assert count("yummy") == 0

def test_normal():
    assert count("I think this is um, hello") == 1

def test_case_sensitive():
    assert count("Um...") == 1


