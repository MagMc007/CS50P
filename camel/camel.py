camel_case=input('camelCase:')
index=None
for i,char in enumerate(camel_case):
    if char.isupper():
        print(i)
        index=i
        break
print(camel_case[index],end='','_',end='',camel_case[index,-1])



