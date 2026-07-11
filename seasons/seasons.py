from datetime import date
import inflect
import sys


def main():
    birth = input("Date of Birth: ")
    try:
        birth_date = date.fromisoformat(birth)
    except ValueError:
        sys.exit("Invalid date")

    minutes = calculate_minutes(birth_date)
    print(convert_to_words(minutes))


def calculate_minutes(birth_date):
    today = date.today()
    days = today - birth_date
    return days.days * 24 * 60


def convert_to_words(minutes):
    p = inflect.engine()
    words = p.number_to_words(minutes, andword="")
    return words.capitalize() + " minutes"


if __name__ == "__main__":
    main()
