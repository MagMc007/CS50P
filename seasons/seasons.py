from datetime import date
import sys
import inflect

def get_birthday():
    user_input = input("Date: ")
    try:
        birthday = datetime.strptime(user_input, "%Y-%M-%D").date()
    except ValueError:
        sys.exit("Invalid date")

def main():
    get_birthday()





if __name__ == "__main__":
    main()
