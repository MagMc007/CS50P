import re



def main():
    print(convert(input("Hours: ")))

def convert_12_to_24_(hour,minute,meridiem):
    if meridiem=="AM":
        if hour == "12":
            hour==0
    elif meriediem == "PM":
        if hour != "12":
            hour+=12
    if not (0<=minute<=60):
        raise ValueError("Invalid minute input")
    if not (0<=hour<24):
        raise ValueError("Invalid hour input")


def convert(s):
    pattern = r"([0-9]{1,2}):?([0-9]{2})? (AM|PM) to ([0-9]{1,2}):?([0-9]{2})? (AM|PM)"
    match = re.fullmatch(pattern, s)
    if not match:
        raise ValueError
    hour1,minute1,meridiem1=match.groups(1:3)
    hour2,minute2,meridiem2=match.groups(4:6)
    

if __name__ == "__main__":
    main()
