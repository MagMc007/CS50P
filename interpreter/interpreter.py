expression=input('your expression here: ').strip().split()
match expression[1]:
    case '-':
        print(float(x-z))
    case '+':
        print(float(x+z))
    case '*':
        print(float(x*z))
    case '/':
        if z!=0:
            print(float(x/z))

