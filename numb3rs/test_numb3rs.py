from numb3rs import validate


def test_valid():
    assert validate("0.0.0.0") == True
    assert validate("1.2.3.4") == True
    assert validate("255.255.255.255") == True


def test_invalid_range():
    assert validate("256.0.0.0") == False
    assert validate("0.256.0.0") == False
    assert validate("0.0.256.0") == False
    assert validate("0.0.0.256") == False
    assert validate("275.3.6.28") == False


def test_invalid_format():
    assert validate("1.2.3") == False
    assert validate("1.2.3.4.5") == False
    assert validate("cat") == False
    assert validate("1.2.3.a") == False
