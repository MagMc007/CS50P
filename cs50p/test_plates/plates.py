def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not s.isalnum():
        return False

    if not 2<=len(s)<=6:
        return False

    if not s[:2].isalpha():
        return False

    if any(char.isdigit() for char in s):
        for i, char in enumerate(s):
            if char.isdigit():
                if char == '0':
                    return False
                if not s[i:].isdigit():
                    return False
                break
    return True

if __name__ == "__main__":
    main()
