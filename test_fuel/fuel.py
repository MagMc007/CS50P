def main():
    fraction = input("Fraction: ")
    try:
        percent  = convert(fraction)
        print(gauge(percent))
    except (ZeroDivisionError,ValueError) as e:
        print(e)



def convert(fraction):
    try:
        x, y = fraction.split('/')
        x,y = int(x),int(y)

        if x>y:\
            raise ValueError("x can't be greater than y")
        if y==0:
            raise ZeroDivisionError("can't divide by zero")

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
