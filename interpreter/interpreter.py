expression=input('your expression here: ').strip().split()
match expression[1]:
    case '-':
        print('%.f'%(x-z))
    case '+':
        print('%.f'%(x+z))
    case '*':
        print('%.f'%(x*z))
    case '/':
        if z!=0:
            print('%.f'%(x/z))

