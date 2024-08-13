expression=input('your expression here: ').strip().split()
match expression[1]:
    case '-':
        print('%.f'%(expression[0]-expression[2]))
    case '+':
        print('%.f'%(expression[0]+expression[2]))
    case '*':
        print('%.f'%(expression[0]*expression[2]))
    case '/':
        if z!=0:
            print('%.f'%(expression[0]/expression[2]))

