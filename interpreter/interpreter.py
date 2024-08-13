expression=input('your expression here: ').split()

match y:
    case '-':
        print(float(x-z))
    case '+':
        print(float(x+z))
    case '*':
        print(float(x*z))
    case '/':
        if z!=0:
            print(float(x/z))

