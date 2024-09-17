import re

def main():
    print(validate(input("IPv4 Address: ").strip()))


def validate(ip):
    pattern = r"^([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})\.([0-9]{1,3})$"
    matches = re.search(pattern,ip)
    if matches:
        numbers = matches.group()

        for i in numbers:
            if not 0 <= int(i) <= 275:
                return False
        return True
    
    return False


if __name__ == "__main__":
    main()
