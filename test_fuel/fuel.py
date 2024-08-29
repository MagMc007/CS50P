def main():
    fraction = input("Fraction: ")
    percent  = convert(fraction)
    print(gauge(percent))


def convert(fraction):
    x,y=input('Fraction: ').split('/')
    x=int(x)
    y=int(y)
    return round((x*100)/y)

def gauge(percentage):

    if percentage <= 1:
        return "E"
    elif 99 <= percentage <= 100:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
