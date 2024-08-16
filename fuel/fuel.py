while True:
    try:
        x,y=input('Fraction').split('/')
        x=int(x)
        y=int(y)
        percent=int((x*100)/y)

   # except (ValueError, ZeroDivisionError):
    #    pass

    else:
        break
        print(f'{percent}%')



