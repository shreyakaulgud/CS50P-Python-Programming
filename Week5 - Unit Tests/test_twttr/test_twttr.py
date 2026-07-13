def main():
    text = input("Input: ")
    print("Output:", shorten(text))


def shorten(word):
    result = ""

    for char in word:
        if char.lower() not in ["a", "e", "i", "o", "u"]:
            result += char

    return result


if __name__ == "__main__":
    main()

from twttr import shorten


def test_lowercase_vowels():
    assert shorten("twitter") == "twttr"


def test_uppercase_vowels():
    assert shorten("TWITTER") == "TWTTR"


def test_mixed_case():
    assert shorten("What's your name?") == "Wht's yr nm?"


def test_numbers():
    assert shorten("CS50") == "CS50"


def test_punctuation():
    assert shorten("Hello, world!") == "Hll, wrld!"
