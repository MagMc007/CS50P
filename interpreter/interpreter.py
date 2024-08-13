
[x,y,z]=input('expression here').split()
result=  None
if y=='+':
    result=int(x)+int(z)
elif y=='-':
    result=int(x)-int(z)
elif y=='*':
    result=int(x)*int(z)
elif y=='/':
    if z!=0:
        result=int(x)/int(z)
print(f'{result:.1f}')
