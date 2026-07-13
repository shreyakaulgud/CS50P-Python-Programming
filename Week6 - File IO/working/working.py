import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    match = re.search(
        r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$",
        s
    )

    if not match:
        raise ValueError

    start_hour, start_min, start_period, end_hour, end_min, end_period = match.groups()

    start_hour = int(start_hour)
    end_hour = int(end_hour)
    start_min = int(start_min or 0)
    end_min = int(end_min or 0)

    if start_hour < 1 or start_hour > 12:
        raise ValueError
    if end_hour < 1 or end_hour > 12:
        raise ValueError
    if start_min < 0 or start_min > 59:
        raise ValueError
    if end_min < 0 or end_min > 59:
        raise ValueError

    start_hour = to_24_hour(start_hour, start_period)
    end_hour = to_24_hour(end_hour, end_period)

    return f"{start_hour:02}:{start_min:02} to {end_hour:02}:{end_min:02}"


def to_24_hour(hour, period):
    if period == "AM":
        if hour == 12:
            return 0
        return hour

    if period == "PM":
        if hour == 12:
            return 12
        return hour + 12


if __name__ == "__main__":
    main()
