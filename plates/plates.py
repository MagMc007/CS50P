def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plate):
    if not plate.isalnum():
        return False

    if not 2<=len(plate)<=6:
        return False

    if not plate[:2].isalpha():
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

main()
