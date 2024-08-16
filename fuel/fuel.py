def percentage(x,y):
    while True:
        x,y=input('Fraction: ').split('/')
        x=int(x)
        y=int(y)
        percentage=int((x*100)/y)
        if percentage<1:
            return 'E'
        elif percentage<=99:
            return 'F'
        else:
            return f'{percentage}%'
try:
    percentage(x,y)
except (ZeroDivisionError , ValueError):
    print("you cannot divide using that")
else:
    print(percentage(x,y)

