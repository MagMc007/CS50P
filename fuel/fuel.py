try:
    x,y=input('Fraction: ').split('/')
    x=int(x)
    y=int(y)
    percentage=int((x*100)/y)
except (ZeroDivisionError , ValueError):
    print('you can't divide using that')
else:
    print(f'{percentage}%')

