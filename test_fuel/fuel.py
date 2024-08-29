def main():
    fraction = input("Fraction: ")
    percentage=convert(fraction)
    print(percentage)
     #print(gauge(percentage))


def convert(fraction):
    try:
        x, y = fraction.split("/")

        x = int(x)
        y = int(y)

        if x > y:
            raise ValueError
        
        return round((x * 100) / y)

    except (ZeroDivisionError, ValueError):
        pass



def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif 99 <= percentage <= 100:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
