import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"([0-9]{1,2}):?([0-9]{2})? (AM|PM) to ([0-9]{1,2}):?([0-9]{2})? (AM|PM)"
    match = re.fullmatch(pattern, s)
    if match:
        
    else:
        raise ValueError

if __name__ == "__main__":
    main()
