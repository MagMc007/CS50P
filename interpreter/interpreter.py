expression=input('your expression here: ').strip().split()
match expression[1]:
    case '-':
        print('%.f'%float(x-z))
    case '+':
        print('%.f'%float(x+z))
    case '*':
        print('%.f'%float(x*z))
    case '/':
        if z!=0:
            print('%.f'%float(x/z))

