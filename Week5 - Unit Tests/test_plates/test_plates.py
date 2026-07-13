from plates import is_valid


def test_length():
    assert is_valid("CS") == True
    assert is_valid("CS50") == True
    assert is_valid("C") == False
    assert is_valid("CS50505") == False


def test_starts_with_two_letters():
    assert is_valid("CS50") == True
    assert is_valid("50CS") == False
    assert is_valid("C550") == False


def test_numbers_at_end():
    assert is_valid("AAA222") == True
    assert is_valid("AAA22A") == False


def test_first_number_not_zero():
    assert is_valid("CS50") == True
    assert is_valid("CS05") == False


def test_no_punctuation():
    assert is_valid("CS50") == True
    assert is_valid("CS.50") == False
    assert is_valid("CS 50") == False
