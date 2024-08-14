def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plate):
    if plate.isalnum():
        if len(plate)<=6:
            if plate[0].isalph() and plate[1].isalph():
                chars=0
                for chars in plate:


    else:
        return False



main()
