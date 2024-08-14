def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plate):
    while plate.isalnum():
        if len(plate)<=6:
            if plate[0].isalph() and plate[1].isalph():
                if plate






    return bool

main()
