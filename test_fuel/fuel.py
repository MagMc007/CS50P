def main():
    fraction = input("Fraction: ")
    percent  = convert(fraction)
    print(gauge(percent))


def convert(fraction):
    try:
        x, y = fraction.split('/')
        x = int(x)
        y = int(y)
        if y==0:
            raise ZeroDivisionError()
        if x>y:
            raise ValueError()

        return round((x*100)/y)

    except (ZeroDivisionError,ValueError):
        raise


def gauge(percentage):

    if percentage <= 1:
        return "E"
    elif 99 <= percentage <= 100:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
