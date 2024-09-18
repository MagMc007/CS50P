import re


def main():
    print(convert(input("Hours: ")))


def convert_12_to_24(hour, minute, meridiem):

    if meridiem == "AM":
        if hour == 12:
            hour == 0
    elif meridiem == "PM":
        if hour != 12:
            hour += 12
        else:
            

    if not (0 <= minute < 60):
        raise ValueError("Invalid minute input")
    if not (0 <= hour < 24):
        raise ValueError("Invalid hour input")

    return f"{hour:02}:{minute:02}"


def convert(s):
    pattern = r"([0-9]{1,2}):?([0-9]{2})? (AM|PM) to ([0-9]{1,2}):?([0-9]{2})? (AM|PM)"
    match = re.fullmatch(pattern, s)
    if not match:
        raise ValueError("wrong time input")
    hour1, minute1, meridiem1, hour2, minute2, meridiem2 = match.groups()

    time1 = convert_12_to_24(int(hour1), int(minute1) if minute1 else 0, meridiem1)
    time2 = convert_12_to_24(int(hour2), int(minute2) if minute2 else 0, meridiem2)
    return f"{time1} to {time2}"


if __name__ == "__main__":
    main()
