x=float(input('x'))
y=input('y')
z=float(input('z'))
match y:
    case '-':
        print(float(x-z))
    case '+':
        print(float(x+z))
    case '*':
        print(float(x*z))
    case '/':
        print(float(x/z))

