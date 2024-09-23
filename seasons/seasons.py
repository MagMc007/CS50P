#from datetime import date
import re





#def main():

def get_birthday():
    user_input = input()
    pattern = r"^([0-9]{1,4})-([0-9]{1,2})-([0-9]{1,2})$"
    date = re.search(pattern, user_input)
    year, month, day = match.groups(date)
    return year, month, day
get_birthday()


#if __name__ == "__main__":
 #   main()
