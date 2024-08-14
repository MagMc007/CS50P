def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plate):
    if plate.isalnum():
        if len(plate)<=6:
            if plate[0].isalpha() and plate[1].isalpha():
                for chars in plate[2:]:
                    if chars
                return True
    else:
        return False

main()
