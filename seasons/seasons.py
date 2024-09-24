from datetime import date
import sys
import inflect


p = inflect.engine()


def main():
    birthday = get_birthday()
    days = calculate_age_in_minutes(birthday)
    print(days_in_words(days))


def get_birthday():
    try:
        user_input = input("Date: ")
        year, month, day = map(int, user_input.split("-"))
        return date(year, month, day)

    except ValueError:
        sys.exit("Invalid date")


def calculate_age_in_minutes(birthday):
    today = date.today()
    days = today.__sub__(birthday)
    return days.days * 24 * 60 + days.seconds // 60


def days_in_words(minutes):
    words = p.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()
