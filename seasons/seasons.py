#from datetime import date
import re
import sys





#def main():

def get_birthday():
    user_input = input()
    pattern = r"^([0-9]{1,4})-([0-9]{2})-([0-9]{2})$"
    match = re.match(pattern, user_input)
    if  match:
        year, month, day = match.groups()
        return year, month, day
    else:
        sys.exit("Invalid date")

get_birthday()


#if __name__ == "__main__":
 #   main()
