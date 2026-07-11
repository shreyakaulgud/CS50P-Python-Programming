from datetime import date
from seasons import calculate_minutes, convert_to_words


def test_calculate_minutes():
    assert calculate_minutes(date.today()) == 0


def test_convert_to_words():
    assert convert_to_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert convert_to_words(1051200) == "One million, fifty-one thousand, two hundred minutes"
