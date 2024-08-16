def percentage(x,y):
    if x
try:
    x,y=input('Fraction: ').split('/')
    x=int(x)
    y=int(y)
    percentage=int((x*100)/y)
except (ZeroDivisionError , ValueError):
    print("you cannot divide using that")
else:
    print(f'{percentage}%')

