def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(plate):
    if plate.isalnum():
        if len(plate)<=6:
            if plate[0].isalphA() and plate[1].isalph():
                if plate[2:].isnum() or plate[3:].isnum() or plate[4:].isnum() or plate[5:].isnum():
                    return True
    else:
        return False

main()
