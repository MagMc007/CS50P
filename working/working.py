import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"(\d):(\d)? (AM|PM) to (\d):(\d)? (AM|PM)"
    match = re.search(pattern, s)
    if match:
        return True






if __name__ == "__main__":
    main()
