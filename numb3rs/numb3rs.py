import re

def main():
    print(validate(input("IPv4 Address: ").strip()))


def validate(ip):
    pattern = r"^([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})$"
    matches = re.search(pattern,ip)
    if not matches:
        return False
    for numbers in matches.group():
        if not (0 <= int(numbers) <= 275):
            return False
    return True




if __name__ == "__main__":
    main()
