def percentage_fuel(x,y):
    while True:
        try:
            x,y=input('Fraction').split('/')
            x=int(x)
            y=int(y)
            percent=int((x*100)/y)
            if percent<1:
                return 'E'
            elif percent



        except (ValueError, ZeroDivisionError):
            pass

        else:
            break




