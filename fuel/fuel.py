def main():
    while True:
        try:
            x,y=input('Fraction: ').split('/')
            x=int(x)
            y=int(y)
            percent=round((x*100)/y)
            if percent<=1:
                return 'E'
            elif 99<=percent<=100:
                return 'F'
            elif percent>100:
                pass
            else:
                return f'{percent}%'

        except (ValueError, ZeroDivisionError):
            pass
print(main())






