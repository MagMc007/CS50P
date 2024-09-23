#from datetime import date
import re
import sys





#def main():

def get_birthday():
    user_input = input()
    pattern = r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$"
    match = re.match(pattern, user_input)
    if  not match:
        sys.exit("Invalid date")
    year, month, day = match.groups()
    if 

    return year, month, day



get_birthday()


#if __name__ == "__main__":
 #   main()
