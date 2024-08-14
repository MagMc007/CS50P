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

     if not plate[0].isalpha() and plate[1].isalpha():
                return False

                if not plate[-1].isaplha():
                return True
    else:
        return False

main()
