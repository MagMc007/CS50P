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
                if 
                    return True
    else:
        return False

main()
