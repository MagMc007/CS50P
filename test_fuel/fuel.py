def main():
    fraction = input("Fraction: ")
    percent  = convert(fraction)
    print(gauge(percent))


def convert(fraction):
    try:
        X, Y = fraction.split("/")
        X, Y = int(X), int(Y)

        if Y == 0:
            raise ZeroDivisionError("Cannot divide by zero.")

        if X > Y:
            raise ValueError("X cannot be greater than Y.")

        percentage = round((X / Y) * 100)
        return percentage

    except ValueError:
        raise ValueError("Invalid input. X and Y must be integers.")




def gauge(percentage):

    if percentage <= 1:
        return "E"
    elif 99 <= percentage <= 100:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
